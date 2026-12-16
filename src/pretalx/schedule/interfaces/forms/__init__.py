# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

from .room import RoomForm
from .schedule import ScheduleReleaseForm
from .slot import QuickScheduleForm, SlotEditorForm
from .widget import WidgetGenerationForm, WidgetSettingsForm

__all__ = [
    "QuickScheduleForm",
    "RoomForm",
    "ScheduleReleaseForm",
    "SlotEditorForm",
    "WidgetGenerationForm",
    "WidgetSettingsForm",
]
