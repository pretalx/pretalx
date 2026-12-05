"""V2-159 (TableSerializer.locale) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.options.get('locale'), self.all_locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.tables.export import ALL_LOCALES, TableSerializer

def _make_serializer(options, all_locales):
    event = SimpleNamespace(locales=["en", "de"], locale="en")
    return SimpleNamespace(event=event, options=options, all_locales=all_locales)

def test_v2_159_bb_01_valid_event_locale():
    s = _make_serializer({"locale": "de"}, all_locales=True)
    assert TableSerializer.locale.func(s) == "de"

def test_v2_159_bb_02_none_locale_with_all_locales_true():
    s = _make_serializer({}, all_locales=True)
    assert TableSerializer.locale.func(s) is None

def test_v2_159_bb_03_all_locales_token_with_all_locales_true():
    s = _make_serializer({"locale": ALL_LOCALES}, all_locales=True)
    assert TableSerializer.locale.func(s) is None

def test_v2_159_bb_04_none_locale_with_all_locales_false():
    s = _make_serializer({}, all_locales=False)
    assert TableSerializer.locale.func(s) == "en"

def test_v2_159_bb_05_all_locales_token_with_all_locales_false():
    s = _make_serializer({"locale": ALL_LOCALES}, all_locales=False)
    assert TableSerializer.locale.func(s) == "en"

def test_v2_159_bb_06_unknown_locale_falls_back_to_event_locale():
    s = _make_serializer({"locale": "fr"}, all_locales=True)
    assert TableSerializer.locale.func(s) == "en"
