# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-131` (`V1SubmitterAccessCodeSerializer.to_representation`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/access_code.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Chủ đề đầu tiên của mã (instance.tracks) | P1: có chủ đề; P2: rỗng (None) | Không áp dụng |
| Loại bài nộp đầu tiên của mã (instance.submission_types) | P1: có loại bài nộp; P2: rỗng (None) | Không áp dụng |
| Yêu cầu HTTP trong ngữ cảnh (context["request"]) | P1: có đối tượng request; P2: không có (None) | Không áp dụng |
| Tham số mở rộng (expand) | P1: không mở rộng trường nào; P2: expand=track; P3: expand=submission_type; P4: expand=track và submission_type | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-131-BB-01` | Phân hoạch | tracks: P2; submission_types: P2; request: P2 (None) | tracks rỗng, submission_types rỗng, context={} | serializer.to_representation(instance) | data['track'] is None và data['submission_type'] is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-02` | Phân hoạch | tracks: P1; submission_types: P1; request: P1; expand: P1 | track.pk=10, submission_type.pk=20, request.query_params={} | serializer.to_representation(instance) | data['track'] == 10 và data['submission_type'] == 20 | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-03` | Phân hoạch | tracks: P1; submission_types: P1; request: P1; expand: P2 (track) | track.pk=10, submission_type.pk=20, expand='track' | serializer.to_representation(instance) | data['track'] là dict serialize từ _track_serializer; data['submission_type'] == 20 | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-04` | Phân hoạch | tracks: P1; submission_types: P1; request: P1; expand: P3 (submission_type) | track.pk=10, submission_type.pk=20, expand='submission_type' | serializer.to_representation(instance) | data['track'] == 10; data['submission_type'] là dict serialize từ _submission_type_serializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-05` | Phân hoạch | tracks: P1; submission_types: P1; request: P1; expand: P4 (cả hai) | track.pk=10, submission_type.pk=20, expand='track,submission_type' | serializer.to_representation(instance) | Cả data['track'] và data['submission_type'] đều được serialize đầy đủ | Đúng như kết quả mong đợi | **Pass** |
| `V2-131-BB-06` | Phân hoạch | tracks: P2; submission_types: P2; request: P1; expand: P4 (cả hai) | tracks rỗng, submission_types rỗng, expand='track,submission_type' | serializer.to_representation(instance) | data['track'] is None và data['submission_type'] is None (không gọi serializer con) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py
"""V2-131 (V1SubmitterAccessCodeSerializer.to_representation) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): instance.tracks, instance.submission_types, context["request"], tham số expand
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.api.serializers.access_code import V1SubmitterAccessCodeSerializer

from pretalx.api.serializers.mixins import PretalxSerializer

def _make_rel(first_obj):
    qs = SimpleNamespace(first=lambda: first_obj)
    return SimpleNamespace(order_by=lambda *args: qs)

def _make_serializer(monkeypatch, request=None):
    monkeypatch.setattr(PretalxSerializer, "to_representation", lambda self, inst: {"code": "ABC"})
    s = V1SubmitterAccessCodeSerializer.__new__(V1SubmitterAccessCodeSerializer)
    s.parent = None
    s._context = {"request": request} if request is not None else {}
    s._track_serializer = SimpleNamespace(
        to_representation=MagicMock(side_effect=lambda obj: {"id": obj.pk, "type": "track"})
    )
    s._submission_type_serializer = SimpleNamespace(
        to_representation=MagicMock(side_effect=lambda obj: {"id": obj.pk, "type": "st"})
    )
    return s

def _make_request(expand=None):
    params = {"expand": expand} if expand else {}
    return SimpleNamespace(query_params=params, GET=params)

def test_V2_131_BB_01_empty_relations_no_request(monkeypatch):
    s = _make_serializer(monkeypatch, request=None)
    inst = SimpleNamespace(tracks=_make_rel(None), submission_types=_make_rel(None))
    data = s.to_representation(inst)
    assert data == {"code": "ABC", "track": None, "submission_type": None}

def test_V2_131_BB_02_relations_present_no_expand(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request())
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=10)),
        submission_types=_make_rel(SimpleNamespace(pk=20)),
    )
    data = s.to_representation(inst)
    assert data == {"code": "ABC", "track": 10, "submission_type": 20}

def test_V2_131_BB_03_expand_track_only(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request("track"))
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=10)),
        submission_types=_make_rel(SimpleNamespace(pk=20)),
    )
    data = s.to_representation(inst)
    assert data["track"] == {"id": 10, "type": "track"}
    assert data["submission_type"] == 20

def test_V2_131_BB_04_expand_submission_type_only(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request("submission_type"))
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=10)),
        submission_types=_make_rel(SimpleNamespace(pk=20)),
    )
    data = s.to_representation(inst)
    assert data["track"] == 10
    assert data["submission_type"] == {"id": 20, "type": "st"}

def test_V2_131_BB_05_expand_both(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request("track,submission_type"))
    inst = SimpleNamespace(
        tracks=_make_rel(SimpleNamespace(pk=10)),
        submission_types=_make_rel(SimpleNamespace(pk=20)),
    )
    data = s.to_representation(inst)
    assert data["track"] == {"id": 10, "type": "track"}
    assert data["submission_type"] == {"id": 20, "type": "st"}

def test_V2_131_BB_06_expand_both_but_relations_empty(monkeypatch):
    s = _make_serializer(monkeypatch, request=_make_request("track,submission_type"))
    inst = SimpleNamespace(tracks=_make_rel(None), submission_types=_make_rel(None))
    data = s.to_representation(inst)
    assert data["track"] is None
    assert data["submission_type"] is None
    s._track_serializer.to_representation.assert_not_called()
    s._submission_type_serializer.to_representation.assert_not_called()
```
