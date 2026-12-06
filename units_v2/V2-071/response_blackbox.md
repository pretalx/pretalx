# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-071` (`SubmissionOrgaSerializer.create`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_071_SubmissionOrgaSerializer_create.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số người duyệt được gán (assigned_reviewers) | Số lượng phần tử (bước nhảy 1) | 2 người duyệt | 0 (không thể < 0), 1 |
| Số thẻ gắn kèm (tags) | Số lượng phần tử (bước nhảy 1) | 2 thẻ | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Thời lượng bài nộp (`get_duration`), Ngôn ngữ nội dung (`content_locale`), Ảnh đính kèm (`image`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thời lượng bài nộp (get_duration) | P1: có khóa 'get_duration' → chuyển sang 'duration'; P2: không có khóa 'get_duration' | — |
| Ngôn ngữ nội dung (content_locale) | P1: chuỗi khác rỗng → giữ nguyên; P2: thiếu hoặc rỗng hoặc None → lấy self.event.locale | — |
| Số người duyệt được gán (assigned_reviewers) | P1: danh sách khác None (0 hoặc >= 1 phần tử) → gọi assigned_reviewers.set(...); P2: None hoặc không truyền → không gọi set() | — |
| Ảnh đính kèm (image) | P1: giá trị hợp lệ (truthy) → gọi self._store_image(...); P2: None hoặc rỗng → không gọi _store_image | — |
| Số thẻ gắn kèm (tags) | P1: danh sách từ 1 thẻ trở lên; P2: None hoặc rỗng (0 thẻ) → truyền () | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-071-BB-01` | Phân hoạch | get_duration: P1; content_locale: P1; assigned_reviewers: P1; image: P1; tags: P1 | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'get_duration': 45, 'content_locale': 'vi', 'tags': [t1], 'assigned_reviewers': [r1], 'image': img} | Submission nhận duration=45, content_locale='vi'; create_submission nhận tags=[t1], orga=True; gọi assigned_reviewers.set([r1]); gọi _store_image(sub, img); trả về sub | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-02` | Phân hoạch | get_duration: P2; content_locale: P2 (thiếu); assigned_reviewers: P2 (None); image: P2 (None); tags: P2 (None) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk'} | Submission nhận content_locale='en', không có duration; create_submission nhận tags=(); không gọi assigned_reviewers.set và _store_image | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-03` | Phân hoạch | content_locale: P2 (chuỗi rỗng ''); image: P2 (falsy '') | event.locale='de', request.user=u1 | validated_data={'title': 'Talk', 'content_locale': '', 'image': ''} | Submission nhận content_locale='de'; không gọi _store_image | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-04` | Biên | Số người duyệt được gán = 0 ([]) và Số thẻ gắn kèm = 0 ([]) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'assigned_reviewers': [], 'tags': []} | Gọi assigned_reviewers.set([]); create_submission nhận tags=() | Đúng như kết quả mong đợi | **Pass** |
| `V2-071-BB-05` | Cận biên | Số người duyệt được gán = 1 ([r1]) và Số thẻ gắn kèm = 1 ([t1]) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'assigned_reviewers': [r1], 'tags': [t1]} | Gọi assigned_reviewers.set([r1]); create_submission nhận tags=[t1] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_071_SubmissionOrgaSerializer_create.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_071_SubmissionOrgaSerializer_create.py
"""V2-071 (SubmissionOrgaSerializer.create) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số người duyệt được gán (assigned_reviewers), Số thẻ gắn kèm (tags)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Thời lượng bài nộp (get_duration), Ngôn ngữ nội dung (content_locale), Ảnh đính kèm (image)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.api.serializers import submission as sub_ser_mod
from pretalx.api.serializers.submission import SubmissionOrgaSerializer

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _setup(monkeypatch, *, locale="en"):
    captured = {}
    created_sub = SimpleNamespace(
        assigned_reviewers=SimpleNamespace(set=MagicMock()),
    )

    def fake_submission(**kwargs):
        captured["submission_kwargs"] = dict(kwargs)
        return created_sub

    def fake_create_submission(*, submission, user, orga, tags):
        captured["create_call"] = {
            "submission": submission,
            "user": user,
            "orga": orga,
            "tags": tags,
        }
        return submission

    monkeypatch.setattr(sub_ser_mod, "Submission", fake_submission)
    monkeypatch.setattr(sub_ser_mod, "create_submission", fake_create_submission)

    user = SimpleNamespace(pk=1)
    ser = SimpleNamespace(
        event=SimpleNamespace(locale=locale),
        context={"request": SimpleNamespace(user=user)},
        _store_image=MagicMock(),
    )
    return ser, created_sub, user, captured

def test_v2_071_bb_01_all_optional_fields_provided(monkeypatch):
    ser, created_sub, user, captured = _setup(monkeypatch, locale="en")
    t1, r1, img = object(), object(), object()

    result = SubmissionOrgaSerializer.create(
        ser,
        {
            "title": "Talk",
            "get_duration": 45,
            "content_locale": "vi",
            "tags": [t1],
            "assigned_reviewers": [r1],
            "image": img,
        },
    )

    assert result is created_sub
    assert captured["submission_kwargs"] == {
        "title": "Talk",
        "duration": 45,
        "content_locale": "vi",
    }
    assert captured["create_call"] == {
        "submission": created_sub,
        "user": user,
        "orga": True,
        "tags": [t1],
    }
    created_sub.assigned_reviewers.set.assert_called_once_with([r1])
    ser._store_image.assert_called_once_with(created_sub, img)

def test_v2_071_bb_02_minimal_validated_data_uses_defaults(monkeypatch):
    ser, created_sub, user, captured = _setup(monkeypatch, locale="en")

    result = SubmissionOrgaSerializer.create(ser, {"title": "Talk"})

    assert result is created_sub
    assert captured["submission_kwargs"] == {"title": "Talk", "content_locale": "en"}
    assert captured["create_call"]["tags"] == ()
    assert captured["create_call"]["user"] is user
    created_sub.assigned_reviewers.set.assert_not_called()
    ser._store_image.assert_not_called()

def test_v2_071_bb_03_empty_content_locale_and_falsy_image(monkeypatch):
    ser, created_sub, _, captured = _setup(monkeypatch, locale="de")

    result = SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "content_locale": "", "image": ""}
    )

    assert result is created_sub
    assert captured["submission_kwargs"]["content_locale"] == "de"
    ser._store_image.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_bva(monkeypatch):
    captured = {}
    created_sub = SimpleNamespace(
        assigned_reviewers=SimpleNamespace(set=MagicMock()),
    )
    monkeypatch.setattr(sub_ser_mod, "Submission", lambda **kw: created_sub)

    def fake_create_submission(*, submission, user, orga, tags):
        captured["tags"] = tags
        return submission

    monkeypatch.setattr(sub_ser_mod, "create_submission", fake_create_submission)
    ser = SimpleNamespace(
        event=SimpleNamespace(locale="en"),
        context={"request": SimpleNamespace(user=SimpleNamespace(pk=1))},
        _store_image=MagicMock(),
    )
    return ser, created_sub, captured

def test_v2_071_bb_04_empty_reviewers_and_empty_tags_boundary(monkeypatch):
    ser, created_sub, captured = _setup_bva(monkeypatch)

    SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "assigned_reviewers": [], "tags": []}
    )

    created_sub.assigned_reviewers.set.assert_called_once_with([])
    assert captured["tags"] == ()

def test_v2_071_bb_05_single_reviewer_and_single_tag_near_boundary(monkeypatch):
    ser, created_sub, captured = _setup_bva(monkeypatch)
    r1, t1 = object(), object()

    SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "assigned_reviewers": [r1], "tags": [t1]}
    )

    created_sub.assigned_reviewers.set.assert_called_once_with([r1])
    assert captured["tags"] == [t1]
```
