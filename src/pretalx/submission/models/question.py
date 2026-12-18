# SPDX-FileCopyrightText: 2017-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

import datetime as dt
from pathlib import Path

from django.core.validators import MinValueValidator, RegexValidator
from django.db import models
from django.urls import reverse
from django.utils.formats import date_format
from django.utils.functional import cached_property
from django.utils.text import format_lazy
from django.utils.timezone import is_naive, now
from django.utils.translation import gettext_lazy as _
from django.utils.translation import pgettext_lazy
from i18nfield.fields import I18nCharField
from i18nfield.strings import override

from pretalx.agenda.rules import is_agenda_visible
from pretalx.common.models.fields import DateField, DateTimeField
from pretalx.common.models.managers import ScopedManager
from pretalx.common.models.mixins import GenerateCode, OrderedModel, PretalxModel
from pretalx.common.text.path import hashed_path
from pretalx.common.text.phrases import phrases
from pretalx.common.urls import EventUrls
from pretalx.event.rules import can_change_event_settings
from pretalx.person.rules import is_reviewer
from pretalx.submission.enums import (
    QuestionIcon,
    QuestionRequired,
    QuestionTarget,
    QuestionVariant,
)
from pretalx.submission.rules import (
    has_team_question_access,
    is_cfp_open,
    orga_can_change_submissions,
)
from pretalx.submission.validators.question import (
    validate_answer_option_identifier_unique,
    validate_question_deadline,
    validate_question_file_types,
    validate_question_identifier_unique,
    validate_question_option_limits,
)


def answer_file_path(instance, filename):
    event_slug = instance.question.event.slug
    question_id = instance.question.pk

    target = instance.question.target
    match target:
        case QuestionTarget.SUBMISSION if instance.submission:
            code = instance.submission.code
        case QuestionTarget.SPEAKER if instance.speaker:
            code = instance.speaker.code
        case _:
            code = f"r{instance.review.pk}"

    target_name = f"q{question_id}-{code}"
    return hashed_path(
        filename, target_name=target_name, upload_dir=f"{event_slug}/question_uploads/"
    )


class QuestionManager(models.Manager):
    def get_queryset(self):
        return (
            super()
            .get_queryset()
            .exclude(active=False)
            .exclude(target=QuestionTarget.REVIEWER)
        )


class AllQuestionManager(models.Manager):
    pass


class AnswerManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().select_related("question", "question__event")


# Question and question option permissions should be in sync
QUESTION_PERMISSIONS = {
    # List and view are assumed to only be used on public questions
    "list": is_cfp_open | is_agenda_visible | orga_can_change_submissions | is_reviewer,
    "view": is_cfp_open | is_agenda_visible | orga_can_change_submissions | is_reviewer,
    "orga_list": orga_can_change_submissions,
    "orga_view": orga_can_change_submissions & has_team_question_access,
    "create": can_change_event_settings,
    "update": can_change_event_settings,
    "delete": can_change_event_settings,
}


class Question(GenerateCode, OrderedModel, PretalxModel):
    """Questions can be asked per :class:`~pretalx.submission.models.submission.Submission`,
    per :class:`pretalx.person.models.SpeakerProfile`, or of reviewers per
    :class:`~pretalx.submission.models.review.Review`.

    Questions can have many types, which offers a flexible framework to give organisers
    the opportunity to get all the information they need."""

    code_length = 8
    code_property = "identifier"
    code_scope = ("event",)

    event = models.ForeignKey(
        to="event.Event", on_delete=models.PROTECT, related_name="questions"
    )
    variant = models.CharField(
        max_length=QuestionVariant.get_max_length(),
        choices=QuestionVariant.choices,
        default=QuestionVariant.STRING,
        verbose_name=_("Field type"),
    )
    target = models.CharField(
        max_length=QuestionTarget.get_max_length(),
        choices=QuestionTarget.choices,
        default=QuestionTarget.SUBMISSION,
        verbose_name="Target",  # Only used in API
    )
    deadline = DateTimeField(
        null=True,
        blank=True,
        verbose_name=_("Deadline"),
        help_text=_("Set a deadline to make this field required after the given date."),
    )
    freeze_after = DateTimeField(
        null=True,
        blank=True,
        verbose_name=_("freeze after"),
        help_text=_(
            "Set a deadline to stop changes to responses after the given date."
        ),
    )
    question_required = models.CharField(
        max_length=QuestionRequired.get_max_length(),
        choices=QuestionRequired.choices,
        default=QuestionRequired.OPTIONAL,
        verbose_name=_("Field required"),
    )
    tracks = models.ManyToManyField(
        to="submission.Track",
        related_name="questions",
        help_text=_(
            "You can limit this field to some tracks. Leave empty to apply to all tracks."
        ),
        verbose_name=_("Tracks"),
        blank=True,
    )
    submission_types = models.ManyToManyField(
        to="submission.SubmissionType",
        related_name="questions",
        help_text=_(
            "You can limit this field to some session types. Leave empty to apply to all session types."
        ),
        verbose_name=_("Session types"),
        blank=True,
    )
    limit_teams = models.ManyToManyField(
        to="event.Team",
        related_name="+",
        help_text=_(
            "You can limit this field to specific teams. Only members of these teams will be able to see responses."
        ),
        verbose_name=_("Limit access"),
        blank=True,
    )
    question = I18nCharField(
        max_length=800,
        verbose_name=pgettext_lazy("display label for custom field", "Label"),
    )
    help_text = I18nCharField(
        null=True,
        blank=True,
        max_length=800,
        verbose_name=_("Help text"),
        help_text=format_lazy(
            "{} {}",
            _("Will appear just like this text below the custom input field."),
            phrases.base.use_markdown,
        ),
    )
    default_answer = models.TextField(
        null=True, blank=True, verbose_name=_("default answer")
    )
    position = models.IntegerField(default=0)
    identifier = models.CharField(
        max_length=190,
        verbose_name=_("Internal identifier"),
        help_text=_(
            "You can enter any value here to make it easier to match the data "
            "with other sources. If you do not input one, we will generate one "
            "automatically."
        ),
        validators=[
            RegexValidator(
                regex=r"^[a-zA-Z0-9.\-_]+$",
                message=_(
                    "The identifier may only contain letters, numbers, dots, "
                    "dashes, and underscores."
                ),
            )
        ],
    )
    active = models.BooleanField(
        default=True,
        verbose_name=_("active"),
        help_text=_("Inactive fields will no longer be shown."),
    )
    contains_personal_data = models.BooleanField(
        default=True,
        verbose_name=_("Responses contain personal data"),
        help_text=_(
            "If a user deletes their account, responses containing personal data will be removed, too."
        ),
    )
    min_length = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name=_("Minimum length"),
        help_text=_(
            "Minimum text length in characters or words (set in CfP settings)."
        ),
    )
    max_length = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name=_("Maximum length"),
        help_text=_(
            "Maximum text length in characters or words (set in CfP settings)."
        ),
    )
    min_number = models.DecimalField(
        decimal_places=6,
        max_digits=16,
        null=True,
        blank=True,
        verbose_name=_("Minimum value"),
    )
    max_number = models.DecimalField(
        decimal_places=6,
        max_digits=16,
        null=True,
        blank=True,
        verbose_name=_("Maximum value"),
    )
    min_options = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name=_("Minimum number of options"),
        help_text=_("Minimum number of options that have to be selected."),
        validators=[MinValueValidator(1)],
    )
    max_options = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name=_("Maximum number of options"),
        help_text=_("Maximum number of options that can be selected."),
        validators=[MinValueValidator(1)],
    )
    allowed_file_types = models.JSONField(
        default=list,
        blank=True,
        verbose_name=_("Allowed file types"),
        help_text=_("Leave empty to allow all supported file types."),
    )
    min_date = DateField(null=True, blank=True, verbose_name=_("Minimum value"))
    max_date = DateField(null=True, blank=True, verbose_name=_("Maximum value"))
    min_datetime = DateTimeField(null=True, blank=True, verbose_name=_("Minimum value"))
    max_datetime = DateTimeField(null=True, blank=True, verbose_name=_("Maximum value"))
    is_public = models.BooleanField(
        default=False,
        verbose_name=_("Publish answers"),
        help_text=_(
            "Responses will be shown on session or speaker pages as appropriate."
        ),
    )
    is_visible_to_reviewers = models.BooleanField(
        default=True,
        verbose_name=_("Show answers to reviewers"),
        help_text=_(
            "Should responses to this field be shown to reviewers? This is helpful if you want to collect personal information, but use anonymous reviews."
        ),
    )
    icon = models.CharField(
        max_length=QuestionIcon.get_max_length(),
        choices=QuestionIcon.choices,
        default=None,
        null=True,
        blank=False,
        verbose_name=_("Icon"),
        help_text=_(
            "Custom URL fields that are shown publicly can use an icon when displaying the link."
        ),
    )
    objects = ScopedManager(event="event", _manager_class=QuestionManager)
    all_objects = ScopedManager(event="event", _manager_class=AllQuestionManager)

    log_prefix = "pretalx.question"

    class Meta:
        verbose_name_plural = _("Custom fields")
        ordering = ("position", "id")
        rules_permissions = QUESTION_PERMISSIONS
        unique_together = [("event", "identifier")]

    @property
    def log_parent(self):
        return self.event

    @cached_property
    def required(self):
        _now = now()
        # Question should become optional in order to be frozen
        if self.read_only:
            return False
        if self.question_required == QuestionRequired.REQUIRED:
            return True
        if self.question_required == QuestionRequired.AFTER_DEADLINE:
            return self.deadline <= _now
        return False

    @property
    def read_only(self):
        return self.freeze_after and (self.freeze_after <= now())

    @property
    def show_icon(self):
        return self.variant == QuestionVariant.URL and self.icon not in ("", "-", None)

    @cached_property
    def icon_url(self):
        if self.show_icon:
            return reverse(
                "api:question-icon", kwargs={"event": self.event.slug, "pk": self.pk}
            )

    class urls(EventUrls):
        base = "{self.event.cfp.urls.questions}{self.pk}/"
        edit = "{base}edit/"
        delete = "{base}delete/"
        toggle = "{base}toggle/"
        download = "{base}download/"

    @property
    def ui_label(self):
        # Organisers can end labels with a colon because they do not anticipate how
        # that looks. We show the version without colon nearly everywhere except in the API
        label = str(self.question)
        return label.rstrip().rstrip(":\uff1a").rstrip() or label

    def __str__(self):
        return self.ui_label

    def clean(self):
        super().clean()
        validate_question_deadline(self)
        validate_question_option_limits(self)
        validate_question_file_types(self)
        if not (self.event_id and self.identifier):
            return
        validate_question_identifier_unique(
            event=self.event, identifier=self.identifier, instance=self
        )

    @staticmethod
    def get_order_queryset(event):
        return event.questions(manager="all_objects").all()

    def get_instance_data(self):
        data = super().get_instance_data()
        if not self._state.adding and self.variant in (
            QuestionVariant.CHOICES,
            QuestionVariant.MULTIPLE,
        ):
            options = list(self.options.values_list("answer", flat=True))
            if options:
                with override(self.event.locale):
                    data["options"] = "\n".join(f"- {option}" for option in options)
        return data


class AnswerOption(GenerateCode, PretalxModel):
    """Provides the possible answers for :class:`~pretalx.submission.models.question.Question`
    objects of variant 'choice' or 'multiple_choice'."""

    code_length = 8
    code_property = "identifier"
    code_scope = ("question",)

    question = models.ForeignKey(
        to="submission.Question", on_delete=models.PROTECT, related_name="options"
    )
    answer = I18nCharField(verbose_name=_("Response"))
    position = models.IntegerField(default=0)
    identifier = models.CharField(
        max_length=190,
        verbose_name=_("Internal identifier"),
        help_text=_(
            "You can enter any value here to make it easier to match the data "
            "with other sources. If you do not input one, we will generate one "
            "automatically."
        ),
        validators=[
            RegexValidator(
                regex=r"^[a-zA-Z0-9.\-_]+$",
                message=_(
                    "The identifier may only contain letters, numbers, dots, "
                    "dashes, and underscores."
                ),
            )
        ],
    )

    objects = ScopedManager(event="question__event")
    log_prefix = "pretalx.question.option"

    class Meta:
        ordering = ("position", "id")
        verbose_name_plural = _("Custom field options")
        rules_permissions = QUESTION_PERMISSIONS
        unique_together = [("question", "identifier")]

    @cached_property
    def event(self):
        return self.question.event

    @property
    def log_parent(self):
        return self.question

    def __str__(self):
        return str(self.answer)

    def clean(self):
        super().clean()
        if not (self.question_id and self.identifier):
            return
        validate_answer_option_identifier_unique(
            question=self.question, identifier=self.identifier, instance=self
        )


class Answer(PretalxModel):
    """Answers are connected to a :class:`~pretalx.submission.models.question.Question`,
    and, depending on type, a :class:`~pretalx.person.models.profile.SpeakerProfile`, a
    :class:`~pretalx.submission.models.submission.Submission`, or a
    :class:`~pretalx.submission.models.review.Review`."""

    log_prefix = "pretalx.submission.answer"

    question = models.ForeignKey(
        to="submission.Question", on_delete=models.PROTECT, related_name="answers"
    )
    submission = models.ForeignKey(
        to="submission.Submission",
        on_delete=models.PROTECT,
        related_name="answers",
        null=True,
        blank=True,
    )
    speaker = models.ForeignKey(
        to="person.SpeakerProfile",
        on_delete=models.PROTECT,
        related_name="answers",
        null=True,
        blank=True,
    )
    review = models.ForeignKey(
        to="submission.Review",
        on_delete=models.PROTECT,
        related_name="answers",
        null=True,
        blank=True,
    )
    answer = models.TextField()
    answer_file = models.FileField(upload_to=answer_file_path, null=True, blank=True)
    options = models.ManyToManyField(
        to="submission.AnswerOption", related_name="answers"
    )

    objects = ScopedManager(event="question__event", _manager_class=AnswerManager)

    class Meta:
        rules_permissions = {
            # Getting the answer API right is even trickier than getting the
            # question API right. Questions and options follow the same logic:
            # if you can see or change the question, the same goes for the option.
            # Not so with answers: Not all answers to public questions are public,
            # for example, and answers to reviewer questions are visible to people
            # depending on both their role and the current review phase.
            # To escape this complexity, we restrict the entire endpoint to people
            # with "change_event_settings" permissions for now, and tackle this
            # properly if there is demand and a) funding or b) contributions.
            "api": can_change_event_settings & orga_can_change_submissions
        }

    @cached_property
    def event(self):
        return self.question.event

    @property
    def _target_field(self):
        return QuestionTarget(self.question.target).answer_field

    @property
    def target_object(self):
        return getattr(self, self._target_field)

    @target_object.setter
    def target_object(self, obj):
        setattr(self, self._target_field, obj)

    @property
    def log_parent(self):
        return self.target_object

    def __str__(self):
        return f"Answer(question={self.question.question}, answer={self.answer})"

    def save(self, *args, update_fields=None, **kwargs):
        if update_fields is not None and "answer_file" in update_fields:
            self.answer = "file://" + self.answer_file.name
            update_fields = {*update_fields, "answer"}
        return super().save(*args, update_fields=update_fields, **kwargs)

    @cached_property
    def boolean_answer(self):
        if self.answer == "True":
            return True
        if self.answer == "False":
            return False

    @property
    def answer_string(self):
        if self.question.variant in ("number", "string", "text", "url"):
            return self.answer or ""
        if self.question.variant == "boolean":
            if self.boolean_answer is True:
                return _("Yes")
            if self.boolean_answer is False:
                return _("No")
            return ""
        if self.question.variant in ("date", "datetime"):
            try:
                value = dt.datetime.fromisoformat(str(self.answer))
                if self.question.variant == "date":
                    return date_format(value.date(), "SHORT_DATE_FORMAT")
                if is_naive(value):
                    value = value.replace(tzinfo=self.event.tz)
                return date_format(
                    value.astimezone(self.event.tz), "SHORT_DATETIME_FORMAT"
                )
            except (ValueError, OverflowError):
                return self.answer
        if self.question.variant == "file":
            return self.answer_file.url if self.answer_file else ""
        return ", ".join(str(option.answer) for option in self.options.all())

    @property
    def file_name(self):
        return Path(self.answer_file.name).name if self.answer_file else ""

    @property
    def is_answered(self):
        return bool(self.answer_string)

    def log_action(self, *args, **kwargs):
        kwargs.setdefault("content_object", self.target_object)
        return super().log_action(*args, **kwargs)
