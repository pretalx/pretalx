"""V2-045 (CfPFlow.update_field_config) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): step_id trong config, field_key trong fields, label, help_text
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.cfp.flow.base import BaseCfPStep

from pretalx.cfp.flow.flow import CfPFlow

from tests.factories import EventFactory

class _CustomStep(BaseCfPStep):
    identifier = "mystep"
    label = "My Step"
    priority = 25

    def is_completed(self, request):
        return True

class _DupInfoStep(BaseCfPStep):
    identifier = "info"
    label = "Dup Info"
    priority = 10

    def is_completed(self, request):
        return True

def _plugin_response(mocker, response):
    # giả lập plugin trả lời tín hiệu cfp_steps (plugin cần được bật cho event)
    mocker.patch(
        "pretalx.cfp.flow.flow.cfp_steps.send_robust", return_value=[(None, response)]
    )

def _plain(fields):
    # label/help_text được lưu dạng i18n {"en": ...}; quy về chuỗi để so với bảng
    return [{k: (v.get("en") if isinstance(v, dict) else v) for k, v in f.items()} for f in fields]

@pytest.mark.django_db
def test_U129_BB_01():
    event = EventFactory()
    event.cfp.settings["flow"] = {"steps": {}}
    event.cfp.save()
    flow = CfPFlow(event)
    flow.update_field_config("info", "title", label="T", help_text="H")
    event.cfp.refresh_from_db()
    assert _plain(event.cfp.settings["flow"]["steps"]["info"]["fields"]) == [
        {"key": "title", "label": "T", "help_text": "H"}
    ]

@pytest.mark.django_db
def test_U129_BB_02():
    event = EventFactory()
    event.cfp.settings["flow"] = {
        "steps": {"info": {"fields": [{"key": "title", "label": "Old", "help_text": "OldH"}]}}
    }
    event.cfp.save()
    flow = CfPFlow(event)
    flow.update_field_config("info", "title", label="", help_text=None)
    event.cfp.refresh_from_db()
    assert _plain(event.cfp.settings["flow"]["steps"]["info"]["fields"]) == [
        {"key": "title", "label": "Old", "help_text": "OldH"}
    ]

@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: config.copy() là shallow copy nên self.config không được cập nhật khi chưa có khóa 'steps'",
    strict=True,
)
def test_U129_BB_03():
    event = EventFactory()
    flow = CfPFlow(event)
    assert flow.config == {}
    flow.update_field_config("profile", "name", label="N")
    event.cfp.refresh_from_db()
    assert event.cfp.settings["flow"]["steps"]["profile"]["fields"] == [
        {"key": "name", "label": "N"}
    ]
    assert flow.config["steps"]["profile"]["fields"] == [{"key": "name", "label": "N"}]
