# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-193` (`search_speakers`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_193_search_speakers.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Query | P1: chuỗi không rỗng (VD "alice"); P2: chuỗi rỗng "" | không có |
| Prefix | P1: chuỗi rỗng "" (mặc định); P2: chuỗi tiền tố quan hệ (VD "speakers__") | không có |
| Include_email | P1: True (tìm theo tên và email); P2: False (chỉ tìm theo tên) | không có |
| Or_q | P1: None (khởi tạo Q() rỗng); P2: biểu thức Q(...) không rỗng | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-193-BB-01` | Phân hoạch | query: P1; prefix: P1; include_email: P1; or_q: P1 | stub speaker_name_expression, speaker_email_expression, qs | search_speakers(qs, "alice") | Gọi qs.alias(search_speaker_name=..., search_speaker_email=...) và filter(Q(search_speaker_name__icontains="alice") \| Q(search_speaker_email__icontains="alice")) | Đúng như kết quả mong đợi | **Pass** |
| `V2-193-BB-02` | Phân hoạch | query: P1; prefix: P1; include_email: P2; or_q: P1 | stub speaker_name_expression, qs | search_speakers(qs, "bob", include_email=False) | Chỉ gọi qs.alias(search_speaker_name=...) (không gọi speaker_email_expression), filter(Q(search_speaker_name__icontains="bob")) | Đúng như kết quả mong đợi | **Pass** |
| `V2-193-BB-03` | Phân hoạch | query: P1; prefix: P2; include_email: P1; or_q: P2 | stub speaker_name_expression, speaker_email_expression, qs | search_speakers(qs, "carol", prefix="speakers__", include_email=True, or_q=Q(code__icontains="carol")) | Truyền prefix="speakers__" vào cả hai expression; filter ghép OR với Q(code__icontains="carol") | Đúng như kết quả mong đợi | **Pass** |
| `V2-193-BB-04` | Phân hoạch | query: P2; prefix: P2; include_email: P2; or_q: P2 | stub speaker_name_expression, qs | search_speakers(qs, "", prefix="user__", include_email=False, or_q=Q(title__icontains="x")) | Truyền prefix="user__" vào speaker_name_expression; filter ghép OR Q(title__icontains="x") với Q(search_speaker_name__icontains="") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_193_search_speakers.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_193_search_speakers.py
"""V2-193 (search_speakers) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): query, prefix, include_email, or_q
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from django.db.models import Q

from pretalx.submission.domain.queries import submission as sub_queries

from pretalx.submission.domain.queries.submission import search_speakers

class _StubQuerySet:
    def __init__(self):
        self.aliases = None
        self.filter_arg = None
        self.result = object()

    def alias(self, **kwargs):
        self.aliases = kwargs
        return self

    def filter(self, q):
        self.filter_arg = q
        return self.result

def test_V2_193_BB_01(monkeypatch):
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"NAME({p})")
    monkeypatch.setattr(sub_queries, "speaker_email_expression", lambda p: f"EMAIL({p})")
    qs = _StubQuerySet()

    res = search_speakers(qs, "alice")

    assert res is qs.result
    assert qs.aliases == {
        "search_speaker_name": "NAME()",
        "search_speaker_email": "EMAIL()",
    }
    expected = Q(search_speaker_name__icontains="alice") | Q(
        search_speaker_email__icontains="alice"
    )
    assert qs.filter_arg == expected

def test_V2_193_BB_02(monkeypatch):
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"NAME({p})")
    email_called = False

    def _fail_email(p):
        nonlocal email_called
        email_called = True
        return f"EMAIL({p})"

    monkeypatch.setattr(sub_queries, "speaker_email_expression", _fail_email)
    qs = _StubQuerySet()

    res = search_speakers(qs, "bob", include_email=False)

    assert res is qs.result
    assert not email_called
    assert qs.aliases == {"search_speaker_name": "NAME()"}
    assert qs.filter_arg == Q(search_speaker_name__icontains="bob")

def test_V2_193_BB_03(monkeypatch):
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"NAME({p})")
    monkeypatch.setattr(sub_queries, "speaker_email_expression", lambda p: f"EMAIL({p})")
    qs = _StubQuerySet()
    base_q = Q(code__icontains="carol")

    res = search_speakers(
        qs, "carol", prefix="speakers__", include_email=True, or_q=base_q
    )

    assert res is qs.result
    assert qs.aliases == {
        "search_speaker_name": "NAME(speakers__)",
        "search_speaker_email": "EMAIL(speakers__)",
    }
    expected = (
        Q(code__icontains="carol")
        | Q(search_speaker_name__icontains="carol")
        | Q(search_speaker_email__icontains="carol")
    )
    assert qs.filter_arg == expected

def test_V2_193_BB_04(monkeypatch):
    monkeypatch.setattr(sub_queries, "speaker_name_expression", lambda p: f"NAME({p})")
    qs = _StubQuerySet()
    base_q = Q(title__icontains="x")

    res = search_speakers(
        qs, "", prefix="user__", include_email=False, or_q=base_q
    )

    assert res is qs.result
    assert qs.aliases == {"search_speaker_name": "NAME(user__)"}
    expected = Q(title__icontains="x") | Q(search_speaker_name__icontains="")
    assert qs.filter_arg == expected
```
