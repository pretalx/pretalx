# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-141` (`ProfileStep.set_data`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_141_ProfileStep_set_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self có request | P1: có | P2: không có thuộc tính request |
| Request.method | P1: POST; P2: GET | — |
| POST avatar_action | P1: 'upload'/'remove'/'select_N'; P2: 'keep'; P3: thiếu/rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-141-BB-01` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P1 | cfp_session có data['profile'] | POST avatar_action='remove', set_data({'name':'A'}) | cfp_session['data']['profile']['avatar_action']=='remove' và dữ liệu name được lưu | Đúng như kết quả mong đợi | **Pass** |
| `V2-141-BB-02` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P2 | như trên | POST avatar_action='keep', set_data({'name':'A'}) | Không lưu khóa avatar_action; name được lưu | Đúng như kết quả mong đợi | **Pass** |
| `V2-141-BB-03` | Phân hoạch | self có request: P1; request.method: P1; POST avatar_action: P3 | như trên | POST không có avatar_action, set_data({'name':'A'}) | Không lưu khóa avatar_action | Đúng như kết quả mong đợi | **Pass** |
| `V2-141-BB-04` | Phân hoạch | self có request: P1; request.method: P2 | request GET | set_data({'name':'A'}) | Chỉ gọi super().set_data, không có avatar_action | Đúng như kết quả mong đợi | **Pass** |
| `V2-141-BB-05` | Phân hoạch | self có request: P2 | step chưa gán request | set_data({'name':'A'}) | Không ném AttributeError; chỉ lưu data [NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request] | Fail (NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request) | **Fail** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_141_ProfileStep_set_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_141_ProfileStep_set_data.py
"""V2-141 (ProfileStep.set_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self có request, request.method, POST avatar_action
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.cfp.flow.steps import ProfileStep


class _Session(dict):
    modified = False


_rf = RequestFactory()


def _make_request(event, *, method="get", post_data=None):
    if method == "post":
        request = _rf.post(f"/{event.slug}/submit/tmp1/profile/", data=post_data or {})
    else:
        request = _rf.get(f"/{event.slug}/submit/tmp1/profile/")
    request.event = event
    request.session = _Session(
        {"cfp": {"tmp1": {"data": {"profile": {}}, "initial": {}, "files": {}}}}
    )
    request.resolver_match = SimpleNamespace(kwargs={"event": event.slug, "tmpid": "tmp1"})
    return request


@pytest.mark.parametrize(
    "method, post_data, expected_action",
    [
        ("post", {"avatar_action": "remove"}, "remove"),
        ("post", {"avatar_action": "keep"}, None),
        ("post", {}, None),
        ("get", None, None),
    ],
    ids=["V2-141-BB-01", "V2-141-BB-02", "V2-141-BB-03", "V2-141-BB-04"],
)
def test_profile_step_set_data(method, post_data, expected_action):
    event = SimpleNamespace(slug="conf")
    request = _make_request(event, method=method, post_data=post_data)
    step = ProfileStep(event)
    step.request = request
    step.set_data({"name": "A"})
    stored = request.session["cfp"]["tmp1"]["data"]["profile"]
    assert stored["name"] == "A"
    if expected_action:
        assert stored["avatar_action"] == expected_action
    else:
        assert "avatar_action" not in stored


# NGHI LỖI: BaseCfPStep.__init__ gán request=None nên hasattr(self, 'request') luôn True; self.request.method ném AttributeError khi step chưa gán request
def test_V2_141_BB_05():
    event = SimpleNamespace(slug="conf")
    step = ProfileStep(event)  # chưa gán request (request=None)
    step.cfp_session = {"data": {"profile": {}}, "initial": {}, "files": {}}
    step.set_data({"name": "A"})
    assert step.cfp_session["data"]["profile"] == {"name": "A"}
```
