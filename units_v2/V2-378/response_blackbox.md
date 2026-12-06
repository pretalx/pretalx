# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-378` (`annotate_requires_signup`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_378_annotate_requires_signup.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Tiền tố trường quan hệ (`target`) | Độ dài chuỗi (bước nhảy 1 ký tự) | `"submission"` (10 ký tự) | 0 ký tự (`""`) (không thể < 0), 1 ký tự (`"s"`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Chú thích có sẵn của tập truy vấn (`queryset.query.annotations` = `{}`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Chú thích có sẵn của tập truy vấn (`queryset.query.annotations`) | P1: đã chứa `"_annotated_requires_signup"`; P2: chưa chứa `"_annotated_requires_signup"` | — |
| Tiền tố trường quan hệ (`target`) | P1: `None` hoặc `""` (không tiền tố); P2: chuỗi không rỗng (vd `"submission"`) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-378-BB-01` | Phân hoạch | annotations: P1; target: P1 | queryset.query.annotations = {"_annotated_requires_signup": ...} | annotate_requires_signup(queryset, target=None) | Trả về nguyên queryset, không gọi queryset.annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-02` | Phân hoạch | annotations: P2; target: P1 | queryset.query.annotations = {} | annotate_requires_signup(queryset, target=None) | Gọi queryset.annotate(_annotated_requires_signup=Case(...)) không tiền tố và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-03` | Phân hoạch | annotations: P2; target: P2 | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="submission") | Gọi queryset.annotate(_annotated_requires_signup=Case(...)) với tiền tố "submission__" cho cả 4 When và trả về kết quả annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-04` | Biên | độ dài target = 0 ("", không thể < 0) | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="") | prefix = "", các khóa When không có tiền tố (attendee_signup_required, ...) | Đúng như kết quả mong đợi | **Pass** |
| `V2-378-BB-05` | Cận biên | độ dài target = 1 ("s") | queryset.query.annotations = {} | annotate_requires_signup(queryset, target="s") | prefix = "s__", các khóa When có tiền tố "s__" (s__attendee_signup_required, ...) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_378_annotate_requires_signup.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_378_annotate_requires_signup.py
"""V2-378 (annotate_requires_signup) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh (OFAT):
    * Tiền tố trường quan hệ (target): Độ dài chuỗi (ε = 1 ký tự), nom = "submission" (10 ký tự), biên = 0 (không thể < 0), 1
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên):
    * Chú thích có sẵn của tập truy vấn (queryset.query.annotations): nom = {}
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from django.db.models import BooleanField, Case
from pretalx.submission.domain.queries.submission import annotate_requires_signup

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_qs(annotations=None):
    annotated_qs = SimpleNamespace(name="annotated_qs")
    qs = SimpleNamespace(
        query=SimpleNamespace(annotations=annotations or {}),
        annotate=MagicMock(return_value=annotated_qs),
    )
    return qs, annotated_qs

def _when_lookups(case_expr):
    return [list(w.condition.children) for w in case_expr.cases]

def test_V2_378_BB_01_already_annotated_returns_unchanged():
    qs, _ = _make_qs(annotations={"_annotated_requires_signup": object()})
    result = annotate_requires_signup(qs, target=None)
    assert result is qs
    qs.annotate.assert_not_called()

def test_V2_378_BB_02_not_annotated_without_target():
    qs, annotated_qs = _make_qs(annotations={})
    result = annotate_requires_signup(qs, target=None)
    assert result is annotated_qs
    qs.annotate.assert_called_once()
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert isinstance(expr, Case)
    assert isinstance(expr.output_field, BooleanField)
    assert expr.default.value is False
    assert _when_lookups(expr) == [
        [("attendee_signup_required", True)],
        [("attendee_signup_required", False)],
        [("track__attendee_signup_required", True)],
        [("submission_type__attendee_signup_required", True)],
    ]

def test_V2_378_BB_03_not_annotated_with_target():
    qs, annotated_qs = _make_qs(annotations={})
    result = annotate_requires_signup(qs, target="submission")
    assert result is annotated_qs
    qs.annotate.assert_called_once()
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert isinstance(expr, Case)
    assert _when_lookups(expr) == [
        [("submission__attendee_signup_required", True)],
        [("submission__attendee_signup_required", False)],
        [("submission__track__attendee_signup_required", True)],
        [("submission__submission_type__attendee_signup_required", True)],
    ]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_qs_bva():
    annotated_qs = SimpleNamespace(name="annotated_qs")
    return SimpleNamespace(
        query=SimpleNamespace(annotations={}),
        annotate=MagicMock(return_value=annotated_qs),
    )

def test_V2_378_BB_04_empty_string_target_boundary():
    qs = _make_qs_bva()
    annotate_requires_signup(qs, target="")
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert _when_lookups(expr) == [
        [("attendee_signup_required", True)],
        [("attendee_signup_required", False)],
        [("track__attendee_signup_required", True)],
        [("submission_type__attendee_signup_required", True)],
    ]

def test_V2_378_BB_05_single_char_target_near_boundary():
    qs = _make_qs_bva()
    annotate_requires_signup(qs, target="s")
    expr = qs.annotate.call_args.kwargs["_annotated_requires_signup"]
    assert _when_lookups(expr) == [
        [("s__attendee_signup_required", True)],
        [("s__attendee_signup_required", False)],
        [("s__track__attendee_signup_required", True)],
        [("s__submission_type__attendee_signup_required", True)],
    ]
```
