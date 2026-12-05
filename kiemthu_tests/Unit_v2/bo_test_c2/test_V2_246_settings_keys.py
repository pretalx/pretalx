# U231 (settings_keys) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db.models import CharField, ForeignKey, ManyToManyField
from django.db.models.fields.related import ManyToOneRel
from pretalx.common import log as log_mod


pytestmark = pytest.mark.unit


def test_settings_keys_extracts_json_and_hierarkey_fields():
    class FormWithFields:
        class Meta:
            json_fields = {"theme": "display_settings", "color": "display_settings"}
            hierarkey_fields = ("mail_from", "reply_to")

    class EmptyForm:
        class Meta:
            pass

    assert log_mod.settings_keys() == []
    assert log_mod.settings_keys(FormWithFields, EmptyForm) == [
        "display_settings.theme",
        "display_settings.color",
        "settings.mail_from",
        "settings.reply_to",
    ]
