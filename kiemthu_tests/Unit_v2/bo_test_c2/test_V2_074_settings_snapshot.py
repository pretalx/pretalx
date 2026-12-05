# U116 (settings_snapshot) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.db.models import CharField, ForeignKey, ManyToManyField
from django.db.models.fields.related import ManyToOneRel
from pretalx.common import log as log_mod


pytestmark = pytest.mark.unit


def test_settings_snapshot_handles_json_defaults_and_hierarkey(monkeypatch):
    class SettingsForm:
        class Meta:
            json_fields = {
                "existing": "display_settings",
                "missing": "display_settings",
                "from_none": "empty_json",
            }
            hierarkey_fields = ("custom_flag",)

    monkeypatch.setattr(
        log_mod, "serialize_setting_value", lambda val, locales: f"{val}:{locales}"
    )

    obj = SimpleNamespace(
        locales=["en"],
        settings=SimpleNamespace(custom_flag="yes"),
        get_instance_data=lambda: {
            "display_settings": {"existing": "dark", "untouched": 123},
            "empty_json": None,
        },
        _meta=SimpleNamespace(
            get_field=lambda path: SimpleNamespace(
                default=lambda: {"missing": "default-val", "from_none": "none-default"}
            )
        ),
    )

    snapshot = log_mod.settings_snapshot(obj, SettingsForm)

    assert snapshot["display_settings.existing"] == "dark"
    assert snapshot["display_settings.missing"] == "default-val"
    assert snapshot["empty_json.from_none"] == "none-default"
    assert snapshot["settings.custom_flag"] == "yes:['en']"
    assert snapshot["display_settings"] == {"untouched": 123}
    assert snapshot["empty_json"] == {}
