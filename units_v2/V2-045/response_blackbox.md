# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-045` (`CfPFlow.update_field_config`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/flow.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_045_CfPFlow_update_field_config.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Step_id trong config | P1: đã có; P2: chưa có (tạo mới) | — |
| Field_key trong fields | P1: đã có; P2: chưa có (append) | — |
| Label | P1: chuỗi khác rỗng; P2: None/'' | — |
| Help_text | P1: chuỗi khác rỗng; P2: None/'' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-045-BB-01` | Phân hoạch | step_id trong config: P2; field_key trong fields: P2; label: P1; help_text: P1 | flow có config {'steps':{}} (chưa có step 'info') | update_field_config('info','title',label='T',help_text='H') | cfp.settings['flow'] lưu steps.info.fields gồm 1 field key='title', label và help_text lưu dạng chuỗi đa ngôn ngữ (bản tiếng Anh 'T' và 'H'); cfp.save() được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-045-BB-02` | Phân hoạch | step_id trong config: P1; field_key trong fields: P1; label: P2; help_text: P2 | config info.fields=[{'key':'title','label':'Old','help_text':'OldH'}] | update_field_config('info','title',label='', help_text=None) | field title giữ nguyên label 'Old', help_text 'OldH' (lưu dạng chuỗi đa ngôn ngữ, bản tiếng Anh); chuỗi rỗng/None không ghi đè | Đúng như kết quả mong đợi | **Pass** |
| `V2-045-BB-03` | Phân hoạch | step_id trong config: P2; field_key trong fields: P2; label: P1; help_text: P2 | self.config == {} (flow chưa từng cấu hình) | update_field_config('profile','name',label='N') | DB lưu steps.profile.fields==[{'key':'name','label':'N'}]; mong đợi self.config cũng phản ánh thay đổi [NGHI LỖI: config.copy() là shallow copy – khi self.config chưa có khóa 'steps' thì step mới chỉ thêm vào bản copy nên self.config không được cập nhật, còn khi đã có 'steps' thì self.config bị sửa tại chỗ (không nhất quán)] | Fail (NGHI LỖI: config.copy() là shallow copy nên self.config không được cập nhật khi chưa có khóa 'steps') | **Fail** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_045_CfPFlow_update_field_config.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_045_CfPFlow_update_field_config.py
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
```
