# V2-314 (OutboxMailTable.value_template_role) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.orga.tables.mail import OutboxMailTable

pytestmark = pytest.mark.unit


def test_V2_314_C2_branch_L198_true_role_present():
    """Phủ nhánh L198->L199 (Đúng): record.template và record.template.role đều truthy."""
    record = SimpleNamespace(template=SimpleNamespace(role="accept"))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) == "accept"


def test_V2_314_C2_branch_L198_false_template_none():
    """Phủ nhánh L198->L200 (Sai): record.template là None."""
    record = SimpleNamespace(template=None)
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None


def test_V2_314_C2_branch_L198_false_role_empty():
    """Phủ nhánh L198->L200 (Sai): record.template có nhưng role rỗng."""
    record = SimpleNamespace(template=SimpleNamespace(role=""))
    assert OutboxMailTable.value_template_role(SimpleNamespace(), record) is None
