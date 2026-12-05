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
