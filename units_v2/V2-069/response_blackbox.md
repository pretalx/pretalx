# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-069` (`V1SubmitterAccessCodeSerializer.update`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/access_code.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm chỉ có các biến trạng thái rời rạc (có/không có khóa và giá trị `None`/khác `None`), không có biến mang biên số.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào**. Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị chủ đề mới (validated_data["track"]) | P1: khác None → gán tracks.set([track]); P2: None hoặc không có khóa | — |
| Khóa 'track' trong dữ liệu gốc (self.initial_data) | P1: có khóa 'track' → xóa tracks.clear() khi giá trị None; P2: không có khóa 'track' → giữ nguyên | — |
| Giá trị loại bài nộp mới (validated_data["submission_type"]) | P1: khác None → gán submission_types.set([st]); P2: None hoặc không có khóa | — |
| Khóa 'submission_type' trong dữ liệu gốc (self.initial_data) | P1: có khóa 'submission_type' → xóa submission_types.clear() khi giá trị None; P2: không có khóa 'submission_type' → giữ nguyên | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-069-BB-01` | Phân hoạch | validated_data['track']: P1; validated_data['submission_type']: P1 | initial_data={'track': 1, 'submission_type': 2} | validated_data={'track': t1, 'submission_type': st1, 'code': 'ABC'} | tracks.set([t1]), submission_types.set([st1]), super().update nhận {'code': 'ABC'}, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-02` | Phân hoạch | validated_data['track']: P2; initial_data['track']: P1; validated_data['submission_type']: P2; initial_data['submission_type']: P1 | initial_data={'track': None, 'submission_type': None} | validated_data={'track': None, 'submission_type': None} | tracks.clear(), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-03` | Phân hoạch | validated_data['track']: P2; initial_data['track']: P2; validated_data['submission_type']: P2; initial_data['submission_type']: P2 | initial_data={'code': 'XYZ'} | validated_data={'code': 'XYZ'} | Không gọi set()/clear() trên tracks và submission_types, trả về instance | Đúng như kết quả mong đợi | **Pass** |
| `V2-069-BB-04` | Phân hoạch | validated_data['track']: P1; validated_data['submission_type']: P2; initial_data['submission_type']: P1 | initial_data={'track': 1, 'submission_type': None} | validated_data={'track': t1, 'submission_type': None} | tracks.set([t1]), submission_types.clear(), trả về instance | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_069_V1SubmitterAccessCodeSerializer_update.py
"""V2-069 (V1SubmitterAccessCodeSerializer.update) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): validated_data["track"], khóa 'track' trong self.initial_data, validated_data["submission_type"], khóa 'submission_type' trong self.initial_data
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.api.serializers.access_code import V1SubmitterAccessCodeSerializer

from pretalx.api.serializers.mixins import PretalxSerializer

pytestmark = pytest.mark.unit

def _setup(monkeypatch, *, initial_data):
    captured = {}

    def fake_super_update(self, instance, validated_data):
        captured["validated_data"] = dict(validated_data)
        return instance

    monkeypatch.setattr(PretalxSerializer, "update", fake_super_update, raising=False)
    ser = object.__new__(V1SubmitterAccessCodeSerializer)
    ser.initial_data = initial_data
    instance = SimpleNamespace(
        tracks=SimpleNamespace(set=MagicMock(), clear=MagicMock()),
        submission_types=SimpleNamespace(set=MagicMock(), clear=MagicMock()),
    )
    return ser, instance, captured

def test_v2_069_bb_01_set_both_track_and_submission_type(monkeypatch):
    t1, st1 = object(), object()
    ser, instance, captured = _setup(
        monkeypatch, initial_data={"track": 1, "submission_type": 2}
    )

    result = ser.update(
        instance, {"track": t1, "submission_type": st1, "code": "ABC"}
    )

    assert result is instance
    assert captured["validated_data"] == {"code": "ABC"}
    instance.tracks.set.assert_called_once_with([t1])
    instance.tracks.clear.assert_not_called()
    instance.submission_types.set.assert_called_once_with([st1])
    instance.submission_types.clear.assert_not_called()

def test_v2_069_bb_02_clear_both_when_none_in_initial_data(monkeypatch):
    ser, instance, _ = _setup(
        monkeypatch, initial_data={"track": None, "submission_type": None}
    )

    result = ser.update(instance, {"track": None, "submission_type": None})

    assert result is instance
    instance.tracks.clear.assert_called_once_with()
    instance.tracks.set.assert_not_called()
    instance.submission_types.clear.assert_called_once_with()
    instance.submission_types.set.assert_not_called()

def test_v2_069_bb_03_leave_both_untouched_when_omitted(monkeypatch):
    ser, instance, captured = _setup(monkeypatch, initial_data={"code": "XYZ"})

    result = ser.update(instance, {"code": "XYZ"})

    assert result is instance
    assert captured["validated_data"] == {"code": "XYZ"}
    instance.tracks.set.assert_not_called()
    instance.tracks.clear.assert_not_called()
    instance.submission_types.set.assert_not_called()
    instance.submission_types.clear.assert_not_called()

def test_v2_069_bb_04_set_track_and_clear_submission_type(monkeypatch):
    t1 = object()
    ser, instance, _ = _setup(
        monkeypatch, initial_data={"track": 1, "submission_type": None}
    )

    result = ser.update(instance, {"track": t1, "submission_type": None})

    assert result is instance
    instance.tracks.set.assert_called_once_with([t1])
    instance.submission_types.clear.assert_called_once_with()
```
