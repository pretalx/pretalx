# V2-270 (I18nStrJSONEncoder.default) — Bộ test Hộp trắng (C2)
import pytest
from django.utils import translation
from i18nfield.strings import LazyI18nString
from i18nfield.utils import I18nJSONEncoder

from pretalx.common.text.serialize import I18nStrJSONEncoder

pytestmark = pytest.mark.unit


def test_c2_branch_L34_L35_lazy_i18n_string():
    encoder = I18nStrJSONEncoder()
    with translation.override("en"):
        result = encoder.default(LazyI18nString({"en": "Talk title"}))
    assert result == "Talk title"


def test_c2_branch_L34_L36_fallback_to_super(monkeypatch):
    called_with = []

    def stub_super_default(self, obj):
        called_with.append(obj)
        return "fallback"

    monkeypatch.setattr(I18nJSONEncoder, "default", stub_super_default)
    encoder = I18nStrJSONEncoder()
    sentinel = object()
    result = encoder.default(sentinel)
    assert result == "fallback"
    assert called_with == [sentinel]
