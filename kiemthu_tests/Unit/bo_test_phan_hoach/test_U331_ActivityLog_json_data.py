# U331 (ActivityLog.json_data) — Bộ test Phân hoạch
import pytest
from pretalx.common.models import ActivityLog


def test_U331_BB_01():
    data = {"a": 1}
    log = ActivityLog(data=data)
    assert log.json_data is data


@pytest.mark.parametrize(
    "data",
    [None, {}],
    ids=["U331-BB-02", "U331-BB-03"],
)
def test_activitylog_json_data_empty(data):
    log = ActivityLog(data=data)
    assert log.json_data == {}
