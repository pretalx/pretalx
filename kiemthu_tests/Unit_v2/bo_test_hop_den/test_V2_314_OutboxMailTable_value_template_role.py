"""V2-314 (OutboxMailTable.value_template_role) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): record.template.role
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): record.template
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.orga.tables.mail import OutboxMailTable

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def test_V2_314_BB_01_template_with_role():
    record = SimpleNamespace(template=SimpleNamespace(role="new_submission"))
    assert (
        OutboxMailTable.value_template_role(SimpleNamespace(), record)
        == "new_submission"
    )

def test_V2_314_BB_02_template_with_none_role():
    record = SimpleNamespace(template=SimpleNamespace(role=None))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None

def test_V2_314_BB_03_template_with_empty_role():
    record = SimpleNamespace(template=SimpleNamespace(role=""))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None

def test_V2_314_BB_04_no_template():
    record = SimpleNamespace(template=None)
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_314_BB_05_boundary_empty_role():
    record = SimpleNamespace(template=SimpleNamespace(role=""))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None

def test_V2_314_BB_06_near_boundary_one_char_role():
    record = SimpleNamespace(template=SimpleNamespace(role="a"))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) == "a"
