# U331 (ActivityLog.json_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.models.log import ActivityLog


pytestmark = pytest.mark.unit


def test_activity_log_json_data_returns_data_when_truthy():
    instance = SimpleNamespace(data={"action": "update"})

    assert ActivityLog.json_data.func(instance) == {"action": "update"}


@pytest.mark.parametrize("raw_data", (None, {}))
def test_activity_log_json_data_returns_empty_dict_when_falsy(raw_data):
    instance = SimpleNamespace(data=raw_data)

    assert ActivityLog.json_data.func(instance) == {}
