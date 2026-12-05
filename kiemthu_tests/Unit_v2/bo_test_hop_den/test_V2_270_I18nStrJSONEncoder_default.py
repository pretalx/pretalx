"""V2-270 (I18nStrJSONEncoder.default) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): obj
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
