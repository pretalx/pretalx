"""V2-189 (UserEventPreferences.clear) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): path (trạng thái (parent, key) từ self._retrieve_parent(path, create=False)), commit
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.person.models.preferences import UserEventPreferences

def _prefs(parent, key):
    retrieve = MagicMock(return_value=(parent, key))
    save = MagicMock()
    return SimpleNamespace(_retrieve_parent=retrieve, save=save)

def test_V2_189_BB_01_existing_key_without_commit():
    parent = {"theme": "dark", "lang": "en"}
    prefs = _prefs(parent, "theme")

    result = UserEventPreferences.clear(prefs, "ui.theme", commit=False)

    assert result is None
    assert parent == {"lang": "en"}
    prefs._retrieve_parent.assert_called_once_with("ui.theme", create=False)
    prefs.save.assert_not_called()

def test_V2_189_BB_02_existing_key_with_commit():
    parent = {"theme": "dark"}
    prefs = _prefs(parent, "theme")

    result = UserEventPreferences.clear(prefs, "ui.theme", commit=True)

    assert result is None
    assert parent == {}
    prefs.save.assert_called_once_with()

def test_V2_189_BB_03_missing_key_in_dict_silent():
    parent = {"lang": "en"}
    prefs = _prefs(parent, "missing")

    result = UserEventPreferences.clear(prefs, "ui.missing")

    assert result is None
    assert parent == {"lang": "en"}
    prefs.save.assert_not_called()

def test_V2_189_BB_04_none_parent_without_commit():
    prefs = _prefs(None, "x")

    result = UserEventPreferences.clear(prefs, "invalid.path.x", commit=False)

    assert result is None
    prefs.save.assert_not_called()

def test_V2_189_BB_05_non_dict_parent_with_commit():
    prefs = _prefs("not-a-dict", "x")

    result = UserEventPreferences.clear(prefs, "scalar.x", commit=True)

    assert result is None
    prefs.save.assert_called_once_with()
