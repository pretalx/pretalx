"""V2-314 (OutboxMailTable.value_template_role) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `record.template.role` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-314 (OutboxMailTable.value_template_role) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace

import pytest

from pretalx.orga.tables.mail import OutboxMailTable

pytestmark = pytest.mark.unit


def test_V2_314_BB_05_boundary_empty_role():
    record = SimpleNamespace(template=SimpleNamespace(role=""))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None


def test_V2_314_BB_06_near_boundary_one_char_role():
    record = SimpleNamespace(template=SimpleNamespace(role="a"))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) == "a"
