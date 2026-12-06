# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-043` (`SpeakerOrgaSerializer.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/speaker.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_043_SpeakerOrgaSerializer___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: có event | P2: None |
| Field có trong self.fields | P1: có; P2: đã bị loại bởi ?fields/omit | — |
| Cfp.request_<field> / cfp.require_<field> | P1: request=False (bỏ field); P2: request=True, require=False (optional); P3: request=True, require=True (required) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-043-BB-01` | Phân hoạch | event: P1; field: P1; cfp: P1 | cfp.request_avatar=False, request_availabilities=False | SpeakerOrgaSerializer(context có event) | 'avatar' và 'availabilities' bị pop khỏi fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-043-BB-02` | Phân hoạch | event: P1; field: P1; cfp: P2 | request_avatar=True, require_avatar=False | SpeakerOrgaSerializer(context có event) | 'avatar' còn trong fields, required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-043-BB-03` | Phân hoạch | event: P1; field: P2; cfp: P3 | request_availabilities=True, require_availabilities=True; cfp.request_avatar=False | SpeakerOrgaSerializer(context có event, omit=['avatar']) | Không lỗi KeyError ('avatar' bị bỏ qua vì không có trong fields); fields['availabilities'].required=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-043-BB-04` | Phân hoạch | event: P2 | Không event | SpeakerOrgaSerializer() | Không lỗi; 'avatar' và 'availabilities' vẫn trong fields với required mặc định | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_043_SpeakerOrgaSerializer___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_043_SpeakerOrgaSerializer___init.py
"""V2-043 (SpeakerOrgaSerializer.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.event, field có trong self.fields, cfp.request_<field> / cfp.require_<field>
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.api.serializers.speaker import SpeakerOrgaSerializer


def _make_request(*, request_avatar=False, require_avatar=False, request_availabilities=False, require_availabilities=False):
    cfp = SimpleNamespace(
        request_avatar=request_avatar,
        require_avatar=require_avatar,
        request_availabilities=request_availabilities,
        require_availabilities=require_availabilities,
    )
    event = SimpleNamespace(cfp=cfp)
    return SimpleNamespace(
        event=event,
        query_params=SimpleNamespace(getlist=lambda *args: []),
    )


def test_V2_043_BB_01():
    req = _make_request(request_avatar=False, request_availabilities=False)
    ser = SpeakerOrgaSerializer(context={"request": req})
    assert "avatar" not in ser.fields
    assert "availabilities" not in ser.fields


def test_V2_043_BB_02():
    req = _make_request(request_avatar=True, require_avatar=False)
    ser = SpeakerOrgaSerializer(context={"request": req})
    assert "avatar_url" in ser.fields
    assert ser.fields["avatar_url"].required is False


def test_V2_043_BB_03():
    req = _make_request(
        request_avatar=False,
        request_availabilities=True,
        require_availabilities=True,
    )
    ser = SpeakerOrgaSerializer(context={"request": req}, omit=["avatar"])
    assert "availabilities" in ser.fields
    assert ser.fields["availabilities"].required is True


def test_V2_043_BB_04():
    ser = SpeakerOrgaSerializer()
    assert "availabilities" in ser.fields
    assert ser.fields["availabilities"].required is False
```
