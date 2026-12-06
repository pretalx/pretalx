# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-124` (`SpeakerProfile.compute_guid`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/models/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_124_SpeakerProfile_compute_guid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mã người dùng liên kết (self.user_id) | P1: có giá trị (truthy); P2: None hoặc falsy | — |
| Mã định danh của user (self.user.code) | P1: chuỗi khác rỗng (dùng tiền tố 'user' khi có user_id); P2: rỗng '' hoặc None (dùng lại self.code) | — |
| Mã hồ sơ diễn giả (self.code) | P1: chuỗi khác rỗng (dùng tiền tố 'speaker' khi không có user.code); P2: rỗng '' hoặc None (trả về None nếu cũng không có user.code) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-124-BB-01` | Phân hoạch | user_id: P1; user.code: P1; self.code: P1 | instance_id = UUID(...) | user_id=1, user.code='USR1', code='SPK1' | str(uuid5(instance_id, 'user:USR1')) | Đúng như kết quả mong đợi | **Pass** |
| `V2-124-BB-02` | Phân hoạch | user_id: P1; user.code: P2; self.code: P1 | instance_id = UUID(...) | user_id=1, user.code='', code='SPK1' | str(uuid5(instance_id, 'speaker:SPK1')) | Đúng như kết quả mong đợi | **Pass** |
| `V2-124-BB-03` | Phân hoạch | user_id: P2; self.code: P1 | instance_id = UUID(...) | user_id=None, user=None, code='SPK2' | str(uuid5(instance_id, 'speaker:SPK2')) | Đúng như kết quả mong đợi | **Pass** |
| `V2-124-BB-04` | Phân hoạch | user_id: P2; self.code: P2 | instance_id = UUID(...) | user_id=None, user=None, code='' | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-124-BB-05` | Phân hoạch | user_id: P1; user.code: P2; self.code: P2 | instance_id = UUID(...) | user_id=5, user.code=None, code=None | None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_124_SpeakerProfile_compute_guid.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_124_SpeakerProfile_compute_guid.py
"""V2-124 (SpeakerProfile.compute_guid) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.user_id, self.user.code, self.code
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import uuid

from types import SimpleNamespace

import pytest

from pretalx.person.models import profile as profile_module

from pretalx.person.models.profile import SpeakerProfile

pytestmark = pytest.mark.unit

INSTANCE_UUID = uuid.UUID("12345678-1234-5678-1234-567812345678")

@pytest.fixture
def stub_global_settings(monkeypatch):
    monkeypatch.setattr(
        profile_module,
        "GlobalSettings",
        lambda: SimpleNamespace(get_instance_identifier=lambda: INSTANCE_UUID),
    )

def test_V2_124_BB_01(stub_global_settings):
    prof = SimpleNamespace(
        user_id=1, user=SimpleNamespace(code="USR1"), code="SPK1"
    )
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "user:USR1")
    )

def test_V2_124_BB_02(stub_global_settings):
    prof = SimpleNamespace(user_id=1, user=SimpleNamespace(code=""), code="SPK1")
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "speaker:SPK1")
    )

def test_V2_124_BB_03(stub_global_settings):
    prof = SimpleNamespace(user_id=None, user=None, code="SPK2")
    assert SpeakerProfile.compute_guid(prof) == str(
        uuid.uuid5(INSTANCE_UUID, "speaker:SPK2")
    )

def test_V2_124_BB_04(stub_global_settings):
    prof = SimpleNamespace(user_id=None, user=None, code="")
    assert SpeakerProfile.compute_guid(prof) is None

def test_V2_124_BB_05(stub_global_settings):
    prof = SimpleNamespace(
        user_id=5, user=SimpleNamespace(code=None), code=None
    )
    assert SpeakerProfile.compute_guid(prof) is None
```
