# SPDX-FileCopyrightText: 2017-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

import datetime as dt

from django import forms
from django.core.exceptions import ValidationError
from django_scopes.forms import SafeModelChoiceField

from pretalx.common.forms.widgets import HtmlDateInput, HtmlTimeInput
from pretalx.schedule.domain.slot import move_slot
from pretalx.schedule.models import Room, TalkSlot


class QuickScheduleForm(forms.ModelForm):
    start_date = forms.DateField(widget=HtmlDateInput)
    start_time = forms.TimeField(widget=HtmlTimeInput)

    def __init__(self, *args, event, **kwargs):
        self.event = event
        super().__init__(*args, **kwargs)
        self.fields["room"].queryset = self.event.rooms.visible()
        if self.instance.start:
            self.fields["start_date"].initial = self.instance.start.date()
            self.fields["start_time"].initial = self.instance.start.time()
        else:
            self.fields["start_date"].initial = event.date_from

    def save(self):
        start = dt.datetime.combine(
            self.cleaned_data["start_date"],
            self.cleaned_data["start_time"],
            tzinfo=self.event.tz,
        )
        return move_slot(self.instance, start)

    class Meta:
        model = TalkSlot
        fields = ("room",)
        field_classes = {"room": SafeModelChoiceField}


class EditorDateTimeField(forms.DateTimeField):
    # Very slight sanity checking just so we do not break stdlib in testing
    min_year = 1000
    max_year = 5000

    def to_python(self, value):
        if value not in self.empty_values and not isinstance(value, str):
            raise ValidationError(self.error_messages["invalid"], code="invalid")
        value = super().to_python(value)
        if value and not self.min_year <= value.year <= self.max_year:
            raise ValidationError(self.error_messages["invalid"], code="invalid")
        return value


class EditorRoomField(SafeModelChoiceField):
    def to_python(self, value):
        if isinstance(value, dict):
            value = value.get("id")
        if value not in self.empty_values and (
            isinstance(value, bool) or not isinstance(value, (int, str))
        ):
            raise ValidationError(
                self.error_messages["invalid_choice"], code="invalid_choice"
            )
        return super().to_python(value)


class SlotEditorForm(forms.Form):
    start = EditorDateTimeField(required=False)
    end = EditorDateTimeField(required=False)
    duration = forms.IntegerField(required=False, min_value=0, max_value=2**31 - 1)
    room = EditorRoomField(queryset=Room.objects.none(), required=False)
    title = forms.Field(required=False)

    def __init__(self, *args, event, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["room"].queryset = event.rooms.visible()

    def clean_title(self):
        title = self.cleaned_data["title"]
        if isinstance(title, dict):
            valid = all(isinstance(value, str) for value in title.values())
        else:
            valid = title is None or isinstance(title, str)
        if not valid:
            raise ValidationError("Enter a text.", code="invalid")
        return title
