"""V2-368 (SpeakerProfile.get_display_name) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Tên hồ sơ diễn giả (self.name): Độ dài chuỗi (ε = 1 ký tự), nom = "Nguyen Van A" (12 ký tự), biên = 0, 1
    * Tên tài khoản người dùng (self.user.name): Độ dài chuỗi (ε = 1 ký tự), nom = "Nguyen Van B" (12 ký tự), biên = 0, 1
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Tài khoản liên kết (self.user)
    * Cho phép rỗng (allow_empty)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.person.models.profile import SpeakerProfile

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_368_BB_01_profile_name_takes_precedence():
    profile = SimpleNamespace(name="Alice", user=SimpleNamespace(name="Bob"))
    assert SpeakerProfile.get_display_name(profile) == "Alice"

def test_V2_368_BB_02_fallback_to_user_name():
    profile = SimpleNamespace(name="", user=SimpleNamespace(name="Bob"))
    assert SpeakerProfile.get_display_name(profile) == "Bob"

def test_V2_368_BB_03_empty_name_with_allow_empty_true():
    profile = SimpleNamespace(name=None, user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=True) == ""

def test_V2_368_BB_04_empty_profile_and_user_name_returns_unnamed():
    profile = SimpleNamespace(name="", user=SimpleNamespace(name=""))
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"

def test_V2_368_BB_05_none_name_and_none_user_returns_unnamed():
    profile = SimpleNamespace(name=None, user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_368_BB_06_boundary_profile_name_len_0():
    profile = SimpleNamespace(name="", user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"

def test_V2_368_BB_07_near_boundary_profile_name_len_1():
    profile = SimpleNamespace(name="A", user=None)
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "A"

def test_V2_368_BB_08_boundary_user_name_len_0():
    profile = SimpleNamespace(name="", user=SimpleNamespace(name=""))
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "Unnamed speaker"

def test_V2_368_BB_09_near_boundary_user_name_len_1():
    profile = SimpleNamespace(name="", user=SimpleNamespace(name="B"))
    assert SpeakerProfile.get_display_name(profile, allow_empty=False) == "B"
