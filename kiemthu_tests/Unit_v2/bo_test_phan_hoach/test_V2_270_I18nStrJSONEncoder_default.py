"""V2-270 (I18nStrJSONEncoder.default) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: obj (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-270 (I18nStrJSONEncoder.default) — Bộ test Phân hoạch
import pytest
from django.utils import translation
from i18nfield.strings import LazyI18nString
from i18nfield.utils import I18nJSONEncoder

from pretalx.common.text.serialize import I18nStrJSONEncoder


def test_V2_270_BB_01_lazy_i18n_string_returns_str():
    encoder = I18nStrJSONEncoder()
    with translation.override("en"):
        result = encoder.default(LazyI18nString({"en": "Hello", "de": "Hallo"}))
    assert result == "Hello"
    assert isinstance(result, str)


def test_V2_270_BB_02_non_lazy_string_delegates_to_super(monkeypatch):
    captured = {}

    def fake_super_default(self, obj):
        captured["obj"] = obj
        return "super-result"

    monkeypatch.setattr(I18nJSONEncoder, "default", fake_super_default)
    encoder = I18nStrJSONEncoder()
    custom_obj = {"key": "value"}
    assert encoder.default(custom_obj) == "super-result"
    assert captured["obj"] is custom_obj


def test_V2_270_BB_03_unserializable_object_raises_type_error():
    encoder = I18nStrJSONEncoder()
    with pytest.raises(TypeError):
        encoder.default(object())
