"""V2-240 (ProfilePictureField.has_changed) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.common.forms.fields import ProfilePictureField

pytestmark = pytest.mark.unit

def test_V2_240_BB_01_none_data_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", None) is False

def test_V2_240_BB_02_str_data_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", "upload") is False

def test_V2_240_BB_03_dict_action_keep_returns_false():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "keep"}) is False

def test_V2_240_BB_04_dict_missing_action_defaults_to_keep():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {}) is False

def test_V2_240_BB_05_dict_action_upload_returns_true():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "upload"}) is True

def test_V2_240_BB_06_dict_action_delete_returns_true():
    assert ProfilePictureField.has_changed(SimpleNamespace(), "old.png", {"action": "delete"}) is True
