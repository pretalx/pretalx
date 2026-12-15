# SPDX-FileCopyrightText: 2017-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

import datetime as dt
import json
from functools import partial

from django import forms
from django.utils import timezone
from django.utils.functional import cached_property
from django.utils.text import format_lazy
from django.utils.translation import gettext_lazy as _
from django_scopes.forms import SafeModelChoiceField, SafeModelMultipleChoiceField
from i18nfield.strings import LazyI18nString

from pretalx.cfp.forms import CfPFormMixin, RequestRequire
from pretalx.common.files import (
    FILE_EXTENSIONS,
    FILE_TYPE_GROUP_LABELS,
    FILE_TYPE_GROUPS,
    extensions_from_types,
    is_image_only,
    resolve_file_types,
)
from pretalx.common.forms.fields import DateTimeField, ExtensionFileField
from pretalx.common.forms.mixins import PretalxI18nModelForm, ReadOnlyFlag
from pretalx.common.forms.renderers import InlineFormRenderer
from pretalx.common.forms.validators import (
    MaxDateTimeValidator,
    MaxDateValidator,
    MinDateTimeValidator,
    MinDateValidator,
)
from pretalx.common.forms.widgets import (
    ClearableBasenameFileInput,
    EnhancedSelect,
    EnhancedSelectMultiple,
    FileTypeSelect,
    HtmlDateInput,
    HtmlDateTimeInput,
    IconSelect,
    SegmentedRadioSelect,
)
from pretalx.common.image import validate_image
from pretalx.common.templatetags.rich_text import rich_text
from pretalx.common.text.phrases import phrases
from pretalx.submission.domain.queries.question import (
    active_questions,
    limit_teams_filter,
    question_applies_to_any_submission,
    question_scope_speakers,
    question_scope_submissions,
)
from pretalx.submission.domain.question import apply_uploaded_options, save_answer
from pretalx.submission.enums import QuestionRequired
from pretalx.submission.models import (
    AnswerOption,
    Question,
    QuestionTarget,
    QuestionVariant,
    SubmissionType,
    Track,
)
from pretalx.submission.validators.question import (
    get_option_count_help_text,
    validate_option_count,
    validate_question_min_options_available,
)


def _build_boolean(*, question, initial, help_text, **kwargs):
    widget = forms.CheckboxInput(
        attrs={"required": "required"} if question.required else {}
    )
    return forms.BooleanField(
        widget=widget,
        help_text=help_text,
        initial=((initial == "True") if initial else bool(question.default_answer)),
    )


def _build_number(*, question, initial, help_text, **kwargs):
    return forms.DecimalField(
        help_text=help_text,
        initial=initial,
        min_value=question.min_number,
        max_value=question.max_number,
    )


def _build_url(*, initial, help_text, **kwargs):
    return forms.URLField(help_text=help_text, initial=initial)


def _build_file(*, question, initial, help_text, **kwargs):
    if not question.allowed_file_types:
        return ExtensionFileField(
            help_text=help_text, initial=initial, extensions=FILE_EXTENSIONS
        )
    upload_types = resolve_file_types(question.allowed_file_types)
    extensions = extensions_from_types(upload_types)
    allowed = _("Allowed file types: {extensions}.").format(
        extensions=", ".join(extensions)
    )
    field = ExtensionFileField(
        help_text=format_lazy("{} {}", allowed, help_text) if help_text else allowed,
        initial=initial,
        extensions=extensions,
    )
    if is_image_only(upload_types):
        field.validators.append(validate_image)
    return field


def _build_choices(*, question, initial_object, help_text, **kwargs):
    choices = question.options.all()
    use_radio = len(choices) < 4
    field = forms.ModelChoiceField(
        queryset=choices,
        widget=(forms.RadioSelect if use_radio else EnhancedSelect),
        help_text=help_text,
        required=question.required,
        initial=initial_object.options.first() if initial_object else None,
    )
    if use_radio:
        field.empty_label = None
    return field


def _build_multiple(*, question, initial_object, help_text, **kwargs):
    choices = question.options.all()
    field = forms.ModelMultipleChoiceField(
        queryset=choices,
        widget=(
            forms.CheckboxSelectMultiple if len(choices) < 8 else EnhancedSelectMultiple
        ),
        help_text=get_option_count_help_text(
            help_text, question.min_options, question.max_options
        ),
        initial=initial_object.options.all() if initial_object else None,
    )
    field.validators.append(
        partial(
            validate_option_count,
            min_number=question.min_options,
            max_number=question.max_options,
        )
    )
    return field


def _text_field(*, question, initial, help_text, multiline, **kwargs):
    count_in = question.event.cfp.settings["count_length_in"]
    field = forms.CharField(
        widget=forms.Textarea() if multiline else forms.TextInput(),
        help_text=RequestRequire.get_help_text(
            help_text, question.min_length, question.max_length, count_in
        ),
        initial=initial,
    )
    if question.min_length:
        field.widget.attrs["data-minlength"] = question.min_length
    if question.max_length:
        field.widget.attrs["data-maxlength"] = question.max_length
    if question.min_length or question.max_length:
        field.widget.attrs["data-count-in"] = count_in
    field.validators.append(
        partial(
            RequestRequire.validate_field_length,
            min_length=question.min_length,
            max_length=question.max_length,
            count_in=count_in,
        )
    )
    return field


def _build_date(*, question, initial, help_text, **kwargs):
    attrs = {}
    if question.min_date:
        attrs["data-date-start-date"] = question.min_date.isoformat()
    if question.max_date:
        attrs["data-date-end-date"] = question.max_date.isoformat()
    field = forms.DateField(
        widget=HtmlDateInput(attrs=attrs),
        help_text=help_text,
        initial=dt.datetime.fromisoformat(initial).date() if initial else None,
    )
    _attach_validator(field, question.min_date, MinDateValidator)
    _attach_validator(field, question.max_date, MaxDateValidator)
    return field


def _build_datetime(*, question, initial, help_text, **kwargs):
    attrs = {}
    if question.min_datetime:
        attrs["min"] = question.min_datetime.isoformat()
    if question.max_datetime:
        attrs["max"] = question.max_datetime.isoformat()
    field = DateTimeField(
        widget=HtmlDateTimeInput(attrs=attrs),
        help_text=help_text,
        initial=(
            dt.datetime.fromisoformat(initial).astimezone(question.event.tz)
            if initial
            else None
        ),
    )
    _attach_validator(field, question.min_datetime, MinDateTimeValidator)
    _attach_validator(field, question.max_datetime, MaxDateTimeValidator)
    return field


def _attach_validator(field, value, validator):
    if value:
        field.validators.append(validator(value))


_BUILDERS = {
    QuestionVariant.BOOLEAN: _build_boolean,
    QuestionVariant.NUMBER: _build_number,
    QuestionVariant.STRING: partial(_text_field, multiline=False),
    QuestionVariant.TEXT: partial(_text_field, multiline=True),
    QuestionVariant.URL: _build_url,
    QuestionVariant.FILE: _build_file,
    QuestionVariant.CHOICES: _build_choices,
    QuestionVariant.MULTIPLE: _build_multiple,
    QuestionVariant.DATE: _build_date,
    QuestionVariant.DATETIME: _build_datetime,
}

_TARGET_ATTR = {
    QuestionTarget.SUBMISSION: "submission",
    QuestionTarget.SPEAKER: "speaker",
    QuestionTarget.REVIEWER: "review",
}


def build_question_field(*, question, target_object=None, read_only=False):
    """Build a Django form field for a Question, by variant.

    ``target_object`` is the parent (Submission, SpeakerProfile, or Review)
    the answer belongs to; if it has an existing answer for ``question``,
    the field is pre-populated from it. Otherwise ``question.default_answer``
    is used.
    """
    initial, initial_object = _initial_for_question(question, target_object)
    help_text = rich_text(question.help_text)
    field = _BUILDERS[question.variant](
        question=question,
        initial=initial,
        initial_object=initial_object,
        help_text=help_text,
    )
    field.disabled = read_only or question.read_only
    field.label = question.question
    field.required = question.required
    field.widget.is_required = field.required
    field.original_help_text = question.help_text
    field.widget.attrs.setdefault("placeholder", "")  # XSS
    field.question = question
    field.answer = initial_object
    return field


def _initial_for_question(question, target_object):
    if target_object:
        for answer in target_object.answers.all():
            # Manual lookup to avoid re-querying the DB; looping once for every
            # question is still cheaper than querying the db once per question.
            if answer.question_id == question.id:
                if question.variant == QuestionVariant.FILE:
                    return answer.answer_file, answer
                return answer.answer, answer
    return question.default_answer, None


class QuestionsForm(CfPFormMixin, ReadOnlyFlag, forms.Form):
    class Media:
        js = [forms.Script("common/js/forms/character-limit.js", defer="")]
        css = {"all": ["common/css/forms/character-limit.css"]}

    def __init__(
        self,
        *args,
        event,
        submission=None,
        speaker=None,
        review=None,
        track=None,
        submission_type=None,
        target=QuestionTarget.SUBMISSION,
        for_reviewers=False,
        skip_limited_questions=False,
        speaker_submissions=None,
        user=None,
        **kwargs,
    ):
        self.event = event
        self.submission = submission
        self.speaker = speaker
        self.review = review
        self.track = track or getattr(submission, "track", None)
        self.submission_type = submission_type or getattr(
            submission, "submission_type", None
        )
        self.target_type = target
        self.for_reviewers = for_reviewers

        super().__init__(*args, **kwargs)

        self.queryset = active_questions(
            self.event,
            target=self.target_type,
            track=self.track,
            submission_type=self.submission_type,
            for_reviewers=self.for_reviewers,
            skip_limited=skip_limited_questions,
        )
        if user is not None:
            self.queryset = self.queryset.filter(limit_teams_filter(user)).distinct()
        if speaker_submissions is not None:
            self.queryset = [
                question
                for question in self.queryset.prefetch_related(
                    "tracks", "submission_types"
                )
                if question_applies_to_any_submission(question, speaker_submissions)
            ]
        for question in self.queryset:
            question.event = self.event
            self.fields[f"question_{question.pk}"] = build_question_field(
                question=question,
                target_object=self.target_object_for(question),
                read_only=self.read_only,
            )

    def target_object_for(self, question):
        return getattr(self, _TARGET_ATTR[question.target])

    @cached_property
    def speaker_fields(self):
        return [
            self[name]
            for name, field in self.fields.items()
            if field.question.target == QuestionTarget.SPEAKER
        ]

    @cached_property
    def submission_fields(self):
        return [
            self[name]
            for name, field in self.fields.items()
            if field.question.target == QuestionTarget.SUBMISSION
        ]

    def serialize_answers(self):
        return {
            f"question-{field.question.pk}": (
                field.answer.answer_string if getattr(field, "answer", None) else None
            )
            for field in self.fields.values()
        }

    def save(self, *, submission=None, speaker=None, review=None):
        """Persist all cleaned answers.

        ``submission`` / ``speaker`` / ``review`` provide parent objects
        only known after validation (e.g. creating a new submission). When
        given, they override the values passed to ``__init__`` for this
        call only; ``self`` is not mutated.
        """
        targets = {
            QuestionTarget.SUBMISSION: (
                submission if submission is not None else self.submission
            ),
            QuestionTarget.SPEAKER: (speaker if speaker is not None else self.speaker),
            QuestionTarget.REVIEWER: (review if review is not None else self.review),
        }
        for key, value in self.cleaned_data.items():
            field = self.fields[key]
            target_object = targets[field.question.target]
            if target_object is None:
                raise ValueError(
                    f"Cannot save answer to question {field.question.pk}: "
                    f"no {field.question.target} target object available."
                )
            field.answer = save_answer(
                question=field.question,
                value=value,
                existing=field.answer,
                target_object=target_object,
            )


class QuestionOrgaForm(ReadOnlyFlag, PretalxI18nModelForm):
    allowed_file_types = forms.MultipleChoiceField(
        label=_("Allowed file types"),
        help_text=_(
            "Check a group to allow all of its file types. "
            "Leave everything unchecked to allow all file types."
        ),
        choices=[
            (
                FILE_TYPE_GROUP_LABELS[wildcard],
                [
                    (wildcard, FILE_TYPE_GROUP_LABELS[wildcard]),
                    *(
                        (content_type, ", ".join(extensions))
                        for content_type, extensions in upload_types.items()
                    ),
                ],
            )
            for wildcard, upload_types in FILE_TYPE_GROUPS.items()
        ],
        widget=FileTypeSelect,
        required=False,
    )
    options = forms.FileField(
        label=_("Upload options"),
        widget=ClearableBasenameFileInput,
        help_text=format_lazy(
            "{} {}",
            _(
                "You can upload options here, one option per line. "
                "To use multiple languages, please upload a JSON file with a list of "
                "options:"
            ),
            '<code>[{"en": "English", "de": "Deutsch"}, ...]</code>',
        ),
        required=False,
    )
    options_replace = forms.BooleanField(
        label=_("Replace existing options"),
        help_text=_(
            "If you upload new options, do you want to replace the existing ones? "
            "Please note that this will DELETE all existing responses to this custom field! "
            "If you do not check this, the uploaded options will be added to the "
            "existing ones, without adding duplicates."
        ),
        required=False,
    )

    def __init__(self, *args, event, option_formset=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.event = event
        self.option_formset = option_formset
        self.instance.event = event
        self.target = self.instance.target
        self.fields["icon"].required = False
        self.fields["identifier"].required = False
        if self.target == QuestionTarget.REVIEWER:
            self.fields.pop("is_visible_to_reviewers")
        if self.target != QuestionTarget.SUBMISSION or not event.has_active_tracks:
            self.fields.pop("tracks")
        else:
            self.fields["tracks"].queryset = event.tracks.all()
        if (
            self.target != QuestionTarget.SUBMISSION
            or not event.submission_types.count()
        ):
            self.fields.pop("submission_types")
        else:
            self.fields["submission_types"].queryset = event.submission_types.all()
        self.fields["limit_teams"].queryset = event.teams.all()

    def clean_options(self):
        # read uploaded file, return list of strings or list of i18n strings
        options = self.cleaned_data.get("options")
        if not options:
            return
        try:
            content = options.read().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            raise forms.ValidationError(_("Could not read file.")) from None

        try:
            options = json.loads(content)
            if not isinstance(options, list):
                raise TypeError(_("JSON file does not contain a list."))  # noqa: TRY301  -- caught as fallback to line-split
            if not all(isinstance(opt, dict) for opt in options):
                raise TypeError(_("JSON file does not contain a list of objects."))  # noqa: TRY301  -- caught as fallback to line-split
            return [LazyI18nString(data=opt) for opt in options]
        except (ValueError, TypeError):
            options = content.split("\n")
            return [opt.strip() for opt in options if opt.strip()]

    def _get_pending_option_count(self):
        current = self.instance.options.count() if self.instance.pk else 0
        if uploaded := self.cleaned_data.get("options"):
            if self.cleaned_data.get("options_replace"):
                return len(uploaded)
            return current + len(uploaded)
        if self.option_formset is None or not self.option_formset.is_valid():
            return current
        return sum(
            1
            for option_data in self.option_formset.cleaned_data
            if option_data.get("answer") and not option_data.get("DELETE")
        )

    def clean_identifier(self):
        return self.cleaned_data.get("identifier") or self.instance.identifier

    def clean(self):
        question_required = self.cleaned_data.get("question_required")
        # ``Question.clean()`` already enforces the deadline rule for
        # ``AFTER_DEADLINE``. The remaining checks here are form-only.
        if question_required in (QuestionRequired.OPTIONAL, QuestionRequired.REQUIRED):
            self.cleaned_data["deadline"] = None
        options = self.cleaned_data.get("options")
        options_replace = self.cleaned_data.get("options_replace")
        if options_replace and not options:
            self.add_error(
                "options_replace",
                forms.ValidationError(
                    _("You cannot replace options without uploading new ones.")
                ),
            )
        if self.cleaned_data.get("is_public"):
            self.cleaned_data.pop("limit_teams", None)

    def _post_clean(self):
        super()._post_clean()
        # We have to validate question option count here, because only here,
        # we know exactly what is going to be written to the database.
        try:
            validate_question_min_options_available(
                self.instance, option_count=self._get_pending_option_count()
            )
        except forms.ValidationError as exc:
            self.add_error(None, exc)

    def save(self, *args, **kwargs):
        instance = super().save(*args, **kwargs)
        apply_uploaded_options(
            question=instance,
            options=self.cleaned_data.get("options"),
            replace=bool(self.cleaned_data.get("options_replace")),
        )
        return instance

    class Media:
        js = [forms.Script("orga/js/forms/question.js", defer="")]

    class Meta:
        model = Question
        fields = [
            "identifier",
            "question",
            "help_text",
            "question_required",
            "deadline",
            "freeze_after",
            "variant",
            "is_public",
            "is_visible_to_reviewers",
            "icon",
            "tracks",
            "submission_types",
            "limit_teams",
            "contains_personal_data",
            "min_length",
            "max_length",
            "min_number",
            "max_number",
            "min_date",
            "max_date",
            "min_datetime",
            "max_datetime",
            "min_options",
            "max_options",
            "allowed_file_types",
        ]
        widgets = {
            "deadline": HtmlDateTimeInput,
            "question_required": SegmentedRadioSelect(),
            "freeze_after": HtmlDateTimeInput,
            "min_datetime": HtmlDateTimeInput,
            "max_datetime": HtmlDateTimeInput,
            "min_date": HtmlDateInput,
            "max_date": HtmlDateInput,
            "tracks": EnhancedSelectMultiple,
            "submission_types": EnhancedSelectMultiple,
            "limit_teams": EnhancedSelectMultiple,
            "icon": IconSelect,
        }
        field_classes = {
            "variant": SafeModelChoiceField,
            "tracks": SafeModelMultipleChoiceField,
            "submission_types": SafeModelMultipleChoiceField,
            "limit_teams": SafeModelMultipleChoiceField,
        }


class AnswerOptionForm(ReadOnlyFlag, PretalxI18nModelForm):
    class Meta:
        model = AnswerOption
        fields = ["answer"]


class QuestionReminderForm(forms.Form):
    default_renderer = InlineFormRenderer

    SCOPE_FIELDS = ("role", "track", "submission_type")

    role = forms.ChoiceField(
        choices=(
            ("", phrases.base.all_choices),
            ("accepted", _("Accepted or confirmed speakers")),
            ("confirmed", _("Confirmed speakers")),
        ),
        required=False,
        label=_("Recipients"),
        widget=EnhancedSelect,
    )
    track = SafeModelChoiceField(
        Track.objects.none(), required=False, widget=EnhancedSelect
    )
    submission_type = SafeModelChoiceField(
        SubmissionType.objects.none(), required=False, widget=EnhancedSelect
    )
    questions = SafeModelMultipleChoiceField(
        Question.objects.none(),
        required=False,
        help_text=_("If you select no custom field, all will be used."),
        label=phrases.cfp.custom_fields,
        widget=EnhancedSelectMultiple,
    )

    def __init__(self, *args, event, **kwargs):
        self.event = event
        super().__init__(*args, **kwargs)
        self.fields["submission_type"].queryset = SubmissionType.objects.filter(
            event=event
        )
        if event.has_active_tracks:
            self.fields["track"].queryset = event.tracks.all()
        else:
            self.fields.pop("track", None)
        self.fields["questions"].queryset = self.get_question_queryset()

    def get_question_queryset(self):
        # We want to exclude questions with "freeze after", the deadlines of which have passed
        return (
            Question.objects.filter(
                event=self.event, target__in=["speaker", "submission"]
            )
            .exclude(freeze_after__lt=timezone.now())
            .prefetch_related("tracks", "submission_types")
        )

    def get_submissions(self):
        return question_scope_submissions(
            self.event,
            role=self.cleaned_data["role"],
            track=self.cleaned_data.get("track"),
            submission_type=self.cleaned_data["submission_type"],
        )

    def get_speakers(self, *, submissions=None):
        if not any(self.cleaned_data.get(key) for key in self.SCOPE_FIELDS):
            return question_scope_speakers(self.event)
        if submissions is None:
            submissions = self.get_submissions()
        return question_scope_speakers(self.event, submissions)
