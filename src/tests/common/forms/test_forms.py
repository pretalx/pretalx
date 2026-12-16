# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms
import pytest
from django import forms
from django.forms.models import BaseModelFormSet, inlineformset_factory
from django.test import RequestFactory
from django_scopes import scope

from pretalx.common.forms import (
    I18nEventFormSet,
    I18nFormSet,
    form_instance_from_json,
    save_related_formset,
)
from pretalx.submission.interfaces.forms import AnswerOptionForm, ResourceForm
from pretalx.submission.models import AnswerOption, Question, Resource, Submission
from pretalx.submission.models.question import QuestionVariant
from tests.factories import (
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ResourceFactory,
    SubmissionFactory,
)

pytestmark = [pytest.mark.unit, pytest.mark.django_db]


def make_resource_formset(submission, data):
    formset_class = inlineformset_factory(
        Submission,
        Resource,
        form=ResourceForm,
        formset=BaseModelFormSet,
        can_delete=True,
        extra=0,
    )
    return formset_class(
        data=data, queryset=submission.resources.all(), prefix="resource"
    )


def test_save_related_formset_deletes_marked_forms():
    event = EventFactory()
    submission = SubmissionFactory(event=event)
    with scope(event=event):
        resource = ResourceFactory(submission=submission)

    formset = make_resource_formset(
        submission,
        data={
            "resource-TOTAL_FORMS": "1",
            "resource-INITIAL_FORMS": "1",
            "resource-MIN_NUM_FORMS": "0",
            "resource-MAX_NUM_FORMS": "1000",
            "resource-0-id": str(resource.pk),
            "resource-0-description": resource.description,
            "resource-0-link": resource.link or "",
            "resource-0-resource": "",
            "resource-0-DELETE": "on",
        },
    )

    with scope(event=event):
        assert formset.is_valid()
        save_related_formset(formset, parent=submission, fk_field="submission")

        assert submission.resources.count() == 0


def test_save_related_formset_skips_delete_when_initial_pk_missing():
    event = EventFactory()
    submission = SubmissionFactory(event=event)
    with scope(event=event):
        resource = ResourceFactory(submission=submission)

    formset = make_resource_formset(
        submission,
        data={
            "resource-TOTAL_FORMS": "1",
            "resource-INITIAL_FORMS": "1",
            "resource-MIN_NUM_FORMS": "0",
            "resource-MAX_NUM_FORMS": "1000",
            "resource-0-id": str(resource.pk),
            "resource-0-description": resource.description,
            "resource-0-link": resource.link or "",
            "resource-0-resource": "",
            "resource-0-DELETE": "on",
        },
    )

    with scope(event=event):
        assert formset.is_valid()
        formset.initial_forms[0].instance.pk = None
        save_related_formset(formset, parent=submission, fk_field="submission")

        assert Resource.objects.filter(pk=resource.pk).exists()


def make_option_formset(question, event, formset_class):
    factory = inlineformset_factory(
        Question,
        AnswerOption,
        form=AnswerOptionForm,
        formset=formset_class,
        can_delete=True,
        extra=0,
    )
    return factory(queryset=question.options.all(), event=event)


@pytest.mark.parametrize(
    ("formset_class", "expects_event"),
    ((I18nFormSet, False), (I18nEventFormSet, True)),
    ids=("plain", "event"),
)
def test_i18n_formsets_pass_event_to_child_forms(formset_class, expects_event):
    event = EventFactory()

    with scope(event=event):
        question = QuestionFactory(event=event, variant=QuestionVariant.CHOICES)
        AnswerOptionFactory(question=question, answer="Option")
        formset = make_option_formset(question, event, formset_class)

        assert formset.locales == event.locales
        expected = dict(event.available_content_locales) if expects_event else None
        assert formset.forms[0].locale_names == expected


def test_save_related_formset_saves_only_filled_new_forms():
    event = EventFactory()
    submission = SubmissionFactory(event=event)
    formset = make_resource_formset(
        submission,
        data={
            "resource-TOTAL_FORMS": "3",
            "resource-INITIAL_FORMS": "0",
            "resource-MIN_NUM_FORMS": "0",
            "resource-MAX_NUM_FORMS": "1000",
            "resource-0-description": "Filled",
            "resource-0-link": "https://example.com/filled",
            "resource-0-resource": "",
            "resource-1-description": "",
            "resource-1-link": "",
            "resource-1-resource": "",
            "resource-1-is_public": "on",
            "resource-2-description": "",
            "resource-2-link": "",
            "resource-2-resource": "",
            "resource-2-DELETE": "on",
        },
    )

    with scope(event=event):
        assert formset.is_valid()
        save_related_formset(formset, parent=submission, fk_field="submission")

        assert [(r.description, r.link) for r in submission.resources.all()] == [
            ("Filled", "https://example.com/filled")
        ]


class NameForm(forms.Form):
    name = forms.CharField()

    def __init__(self, *args, prefix_name, **kwargs):
        super().__init__(*args, **kwargs)
        self.prefix_name = prefix_name


def _json_request(body):
    return RequestFactory().post("/", data=body, content_type="application/json")


def test_form_instance_from_json_binds_object():
    form = form_instance_from_json(
        NameForm, _json_request(b'{"name": "Jane"}'), prefix_name="Dr."
    )

    assert form.is_valid()
    assert form.cleaned_data == {"name": "Jane"}
    assert form.prefix_name == "Dr."


@pytest.mark.parametrize(
    "body",
    (b"", b"not json", b"\xff", b"[" * 200000, b"[]", b'"x"'),
    ids=("empty", "invalid", "utf8", "nested", "list", "string"),
)
def test_form_instance_from_json_leaves_form_unbound_on_bad_body(body):
    form = form_instance_from_json(NameForm, _json_request(body), prefix_name="Dr.")

    assert not form.is_bound
    assert not form.is_valid()
    assert form.errors == {}
