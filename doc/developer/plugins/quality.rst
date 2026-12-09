.. SPDX-FileCopyrightText: 2026-present Tobias Kunze
.. SPDX-License-Identifier: CC-BY-SA-4.0

.. _`pluginquality`:

Plugin quality checklist
========================

This is a list of points you should check before publishing a pretalx plugin.

A. Meta
-------

#. The plugin has a clear license.

#. The plugin has an unambiguous name, description, author and category in its
   ``PretalxPluginMeta`` (see :ref:`pluginsetup`).

#. The plugin has a clear versioning scheme. Its latest release works with the
   latest stable pretalx release.

#. The plugin is packaged with standard Python packaging tools and registers
   itself through the ``pretalx.plugin`` entry point (default when following the
   standard plugin setup).

#. The plugin declares all its external dependencies in ``pyproject.toml``.

#. The plugin names a contact address for security issues.

B. Isolation
------------

#. Receivers of event-independent signals like ``periodic_task`` only take
   actions on events they are active in, not all events.

#. Signal receivers start their `dispatch_uid`_ with the plugin name.

#. Templates and static files live in a subdirectory named after the plugin,
   so they do not clash with other plugins or with pretalx.

#. Keys in the event settings store (``event.settings``) and in the user
   session start with the plugin's name.

#. Non-organiser URLs start with ``/p/<pluginname>/``, and API URLs with
   ``api/events/<event>/p/<pluginname>/``, so they do not clash with event
   slugs, other plugins or future pretalx URLs (see :ref:`customview`).

#. ``related_name`` values on foreign keys to pretalx models start with the
   plugin's name or are otherwise very clearly namespaced to prevent future
   collisions.

C. Security
-----------

#. Every organiser view requires a specific permission, through
   ``PermissionRequired`` or a ``has_perm`` check. Remember that the middleware
   only checks that the user may view the event at all.

#. Public views check the ``event.view_event`` permission, for example
   through ``EventPageMixin``. The middleware does not check whether the
   event is public.

#. API views use ``ApiPermission & PluginPermission`` and set
   ``plugin_required``.

#. Querysets in views filter by ``request.event``, including when looking up
   objects by ID.

#. Models with an event relation use ``django_scopes.ScopedManager``, so a
   query outside the event scope raises an error instead of leaking data from
   other events.

#. Important actions are logged with ``log_action``, and the plugin registers
   an ``activitylog_display`` receiver that turns its log entries into
   readable text.

#. HTML returned from signal receivers is a ``SafeString`` only where every
   user-supplied value in it is escaped.

#. If the plugin receives webhooks from an external service, it verifies
   their signature, or it does not trust their content and fetches the data
   from the service's API instead.

D. Privacy
----------

#. The plugin stores no personal data that its features do not need.

#. If the plugin stores personal data about users, it registers a
   ``delete_user`` receiver that removes that data, including the plugin's log
   entries. If ``db_delete`` is set, the receiver also deletes rows with a
   foreign key to the user.

#. Foreign keys to ``Event``, ``Submission`` and ``SpeakerProfile`` use
   ``on_delete=models.CASCADE``, so deleting an event, a proposal or a speaker
   also deletes the plugin's data.

#. Secrets (API keys, tokens, passwords) are not written to the activity log.

E. Internationalisation
-------------------------

#. All user-facing strings in Python code and templates use the `gettext
   calls`_.

#. Text that organisers enter for their attendees uses ``I18nCharField`` or
   ``I18nTextField``, so it can be translated into every event language.

#. The plugin hardcodes no languages, time zones, date formats or time
   formats. Dates and times shown to users use the event's time zone.

F. Functionality
----------------

#. If the plugin has its own models with event data, it registers an
   ``event_copy_data`` receiver, and uses the ID maps the signal provides to
   point copied objects at the new event's tracks, questions, session types
   and so on.

#. ``installed`` and ``uninstalled`` hooks leave the event in a working state,
   also when the organiser turns the plugin on and off repeatedly.

#. ``periodic_task`` receivers are idempotent and finish quickly. If they need
   to run tasks that are longer than a second or two, they dispatch a new task
   after a quick check that this is necessary (e.g. to check if there is a
   currently running task or if the necessary data is present).

#. Outgoing HTTP requests set a timeout, and the plugin keeps working when
   the external service is unreachable.

#. If the plugin adds CfP steps, they have been tested with the whole CfP
   flow, including going back and forth between steps and resuming a draft.

G. Code quality
---------------

#. Unit tests cover important business logic.

#. Functional tests cover important views and forms.

#. Tests check that permission checks work: an anonymous user, a user
   without event access and a user with too few permissions all get rejected.

#. Continuous integration runs the tests on SQLite and PostgreSQL and checks
   code style and packaging. The cookiecutter ships GitHub Actions workflows
   for all of these.

.. _dispatch_uid: https://docs.djangoproject.com/en/stable/topics/signals/#preventing-duplicate-signals
.. _gettext calls: https://docs.djangoproject.com/en/stable/topics/i18n/translation/
