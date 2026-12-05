"""V2-314 (OutboxMailTable.value_template_role) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `record.template.role`, `record.template` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-314 (OutboxMailTable.value_template_role) — Bộ test Phân hoạch (Equivalence Partitioning)
from types import SimpleNamespace

import pytest

from pretalx.orga.tables.mail import OutboxMailTable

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
