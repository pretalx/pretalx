"""V2-396 (Submission.signup_places_left) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.effective_signup_capacity, self.confirmed_signup_count
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.submission.models.submission import Submission

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def test_V2_396_BB_01_unlimited_capacity_returns_none():
    sub = SimpleNamespace(effective_signup_capacity=None, confirmed_signup_count=5)
    assert Submission.signup_places_left.func(sub) is None

def test_V2_396_BB_02_places_remaining():
    sub = SimpleNamespace(effective_signup_capacity=20, confirmed_signup_count=7)
    assert Submission.signup_places_left.func(sub) == 13

def test_V2_396_BB_03_capacity_exact_match():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=10)
    assert Submission.signup_places_left.func(sub) == 0

def test_V2_396_BB_04_over_capacity_clamped_to_zero():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=15)
    assert Submission.signup_places_left.func(sub) == 0

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_396_BB_05_boundary_zero_capacity():
    sub = SimpleNamespace(effective_signup_capacity=0, confirmed_signup_count=0)
    assert Submission.signup_places_left.func(sub) == 0

def test_V2_396_BB_06_near_boundary_capacity_one():
    sub = SimpleNamespace(effective_signup_capacity=1, confirmed_signup_count=0)
    assert Submission.signup_places_left.func(sub) == 1

def test_V2_396_BB_07_boundary_count_equals_capacity():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=10)
    assert Submission.signup_places_left.func(sub) == 0

def test_V2_396_BB_08_near_boundary_count_capacity_minus_1():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=9)
    assert Submission.signup_places_left.func(sub) == 1

def test_V2_396_BB_09_near_boundary_count_capacity_plus_1():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=11)
    assert Submission.signup_places_left.func(sub) == 0


def test_V2_396_BB_10_boundary_count_zero():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=0)
    assert Submission.signup_places_left.func(sub) == 10


def test_V2_396_BB_11_near_boundary_count_one():
    sub = SimpleNamespace(effective_signup_capacity=10, confirmed_signup_count=1)
    assert Submission.signup_places_left.func(sub) == 9
