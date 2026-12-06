"""V2-045 (CfPFlow.update_field_config) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): step_id trong config, field_key trong fields, label, help_text
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.cfp.flow import flow as flow_module
from pretalx.cfp.flow.flow import CfPFlow


def _make_event(monkeypatch, flow_settings):
    monkeypatch.setattr(flow_module, "DEFAULT_STEPS", ())
    monkeypatch.setattr(flow_module.cfp_steps, "send_robust", lambda event: [])
    cfp = SimpleNamespace(
        settings={"flow": flow_settings},
        save=MagicMock(),
    )
    return SimpleNamespace(locales=["en"], cfp=cfp)


def _plain(fields):
    # label/help_text được lưu dạng i18n {"en": ...}; quy về chuỗi để so với bảng
    return [{k: (v.get("en") if isinstance(v, dict) else v) for k, v in f.items()} for f in fields]


def test_V2_045_BB_01(monkeypatch):
    event = _make_event(monkeypatch, {"steps": {}})
    flow = CfPFlow(event)
    flow.update_field_config("info", "title", label="T", help_text="H")
    assert event.cfp.save.called
    assert _plain(event.cfp.settings["flow"]["steps"]["info"]["fields"]) == [
        {"key": "title", "label": "T", "help_text": "H"}
    ]


def test_V2_045_BB_02(monkeypatch):
    event = _make_event(
        monkeypatch,
        {"steps": {"info": {"fields": [{"key": "title", "label": "Old", "help_text": "OldH"}]}}},
    )
    flow = CfPFlow(event)
    flow.update_field_config("info", "title", label="", help_text=None)
    assert event.cfp.save.called
    assert _plain(event.cfp.settings["flow"]["steps"]["info"]["fields"]) == [
        {"key": "title", "label": "Old", "help_text": "OldH"}
    ]


# NGHI LỖI: config.copy() là shallow copy nên self.config không được cập nhật khi chưa có khóa 'steps'
def test_V2_045_BB_03(monkeypatch):
    event = _make_event(monkeypatch, None)
    flow = CfPFlow(event)
    assert flow.config == {}
    flow.update_field_config("profile", "name", label="N")
    assert _plain(event.cfp.settings["flow"]["steps"]["profile"]["fields"]) == [
        {"key": "name", "label": "N"}
    ]
    assert flow.config["steps"]["profile"]["fields"] == [{"key": "name", "label": "N"}]
