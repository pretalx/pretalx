# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-141` (`ProfileStep.set_data`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 427–438)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_141_ProfileStep_set_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 6`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-141-WB-01 | `START → 1 → EXIT` | L433→thoát hàm (Sai) |
| P2 | V2-141-WB-02 | `START → 1 → EXIT` | L433→thoát hàm (Sai) |
| P3 | V2-141-WB-03 | `START → 1 → 2 → EXIT` | L433→L434 (Đúng); L435→thoát hàm (Sai) |
| P4 | V2-141-WB-04 | `START → 1 → 2 → EXIT` | L433→L434 (Đúng); L435→thoát hàm (Sai) |
| P5 | V2-141-WB-05 | `START → 1 → 2 → 3 → EXIT` | L433→L434 (Đúng); L435→L436 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-141-WB-01 | P1 | `test_profile_step_set_data_persists_non_keep_avatar_action[None-None]` | Tham số (request_obj, expected_action) = (None, None); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'name': 'Speaker'}) (+1 thiết lập) | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→thoát hàm (Sai) | Pass |
| V2-141-WB-02 | P2 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj1-None]` | Tham số (request_obj, expected_action) = (RequestFactory().get('/profile/'), None); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'name': 'Speaker'}) (+1 thiết lập) | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→thoát hàm (Sai) | Pass |
| V2-141-WB-03 | P3 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj2-None]` | Tham số (request_obj, expected_action) = (RequestFactory().post('/profile/', {}), None); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'name': 'Speaker'}) (+1 thiết … | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→L434 (Đúng); L435→thoát hàm (Sai) | Pass |
| V2-141-WB-04 | P4 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj3-None]` | Tham số (request_obj, expected_action) = (RequestFactory().post('/profile/', {'avatar_action': 'keep'}), None); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'name':… | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→L434 (Đúng); L435→thoát hàm (Sai) | Pass |
| V2-141-WB-05 | P5 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj4-upload]` | Tham số (request_obj, expected_action) = (RequestFactory().post('/profile/', {'avatar_action': 'upload'}), 'upload'); step = ProfileStep(SimpleNamespace()); step.cfp_session = {'data': {}, 'files': {}}; step.set_data({'… | assert 'avatar_action' not in profile_data; assert profile_data['avatar_action'] == expected_action | L433→L434 (Đúng); L435→L436 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_141_ProfileStep_set_data.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_141_ProfileStep_set_data.py
# U202 (ProfileStep.set_data) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.cfp.flow import steps as steps_module
from pretalx.cfp.flow.steps import InfoStep, ProfileStep
from pretalx.person.enums import EmailVerificationState
from pretalx.submission.models import SubmissionStates


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, result=None):
        self._result = result
        self.filter_kwargs = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def first(self):
        return self._result

def _make_info_step(resources_enabled=False):
    event = SimpleNamespace(cfp=SimpleNamespace(request_resources=resources_enabled))
    return InfoStep(event), event

def _make_request(*, verified=True, access_code=None):
    verification_state = (
        EmailVerificationState.VERIFIED
        if verified
        else EmailVerificationState.UNVERIFIED
    )
    request = SimpleNamespace(
        user=SimpleNamespace(email_verification_state=verification_state),
    )
    if access_code is not None:
        request.access_code = access_code
    return request


@pytest.mark.parametrize(
    ("request_obj", "expected_action"),
    (
        (None, None),
        (RequestFactory().get("/profile/"), None),
        (RequestFactory().post("/profile/", {}), None),
        (RequestFactory().post("/profile/", {"avatar_action": "keep"}), None),
        (RequestFactory().post("/profile/", {"avatar_action": "upload"}), "upload"),
    ),
)
def test_profile_step_set_data_persists_non_keep_avatar_action(
    request_obj, expected_action
):
    step = ProfileStep(SimpleNamespace())
    step.cfp_session = {"data": {}, "files": {}}
    if request_obj is None:
        del step.request
    else:
        step.request = request_obj

    step.set_data({"name": "Speaker"})

    profile_data = step.cfp_session["data"]["profile"]
    if expected_action is None:
        assert "avatar_action" not in profile_data
    else:
        assert profile_data["avatar_action"] == expected_action
```
