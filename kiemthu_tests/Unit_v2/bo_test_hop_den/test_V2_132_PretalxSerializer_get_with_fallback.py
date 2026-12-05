"""V2-132 (PretalxSerializer.get_with_fallback) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): data & key, self.instance
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.api.serializers.mixins import PretalxSerializer

def test_V2_132_BB_01_key_in_data_overrides_instance():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {"title": "New"}, "title") == "New"

def test_V2_132_BB_02_key_in_data_falsy_value_not_overridden():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {"title": None}, "title") is None

def test_V2_132_BB_03_key_missing_falls_back_to_instance_attr():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {}, "title") == "Old"

def test_V2_132_BB_04_key_missing_instance_lacks_attr():
    s = SimpleNamespace(instance=SimpleNamespace(other=1))
    assert PretalxSerializer.get_with_fallback(s, {}, "title") is None

def test_V2_132_BB_05_key_missing_instance_is_none():
    s = SimpleNamespace(instance=None)
    assert PretalxSerializer.get_with_fallback(s, {}, "title") is None
