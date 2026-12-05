"""V2-306 (WriteSessionMailForm.speaker_only_recipients) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): cleaned_data["speakers"], cleaned_data["submissions"]
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.cleaned_data, self.has_filters
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _eval_prop(obj):
    return WriteSessionMailForm.speaker_only_recipients.fget(obj)

def test_V2_306_BB_01_missing_cleaned_data():
    obj = SimpleNamespace(has_filters=False)
    assert _eval_prop(obj) is False

def test_V2_306_BB_02_empty_speakers():
    obj = SimpleNamespace(
        cleaned_data={"speakers": [], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is False

def test_V2_306_BB_03_speakers_only_without_submissions_or_filters():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is True

def test_V2_306_BB_04_speakers_and_submissions():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]},
        has_filters=False,
    )
    assert _eval_prop(obj) is False

def test_V2_306_BB_05_speakers_and_has_filters():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=True,
    )
    assert _eval_prop(obj) is False

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_306_BB_06_boundary_zero_speakers():
    obj = SimpleNamespace(
        cleaned_data={"speakers": [], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is False

def test_V2_306_BB_07_near_boundary_one_speaker_zero_submissions():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": []},
        has_filters=False,
    )
    assert _eval_prop(obj) is True

def test_V2_306_BB_08_near_boundary_one_speaker_one_submission():
    obj = SimpleNamespace(
        cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]},
        has_filters=False,
    )
    assert _eval_prop(obj) is False
