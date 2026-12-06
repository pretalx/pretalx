# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-162` (`conditional_cache_page`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/views/cache.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_162_conditional_cache_page.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.method | P1: 'GET' → kiểm tra condition rồi cache; P2: khác 'GET' (POST, DELETE...) → gọi trực tiếp func | Không có |
| Condition | P1: None → dùng etag_cache_page; P2: hàm trả về True → dùng etag_cache_page; P3: hàm trả về False → gọi trực tiếp func | Không có |
| Timeout, cache, key_prefix, server_timeout, headers | P1: mặc định hoặc giá trị cụ thể → truyền tiếp cho etag_cache_page | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-162-BB-01` | Phân hoạch | request.method: P2 ('POST'); condition: P2 | etag_cache_page được stub | Gọi view đã wrap với POST request | Gọi trực tiếp func, không gọi condition và etag_cache_page | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-02` | Phân hoạch | request.method: P1 ('GET'); condition: P3 (False) | condition trả về False | Gọi view đã wrap với GET request | Bỏ qua cache, gọi trực tiếp func, không gọi etag_cache_page | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-03` | Phân hoạch | request.method: P1 ('GET'); condition: P1 (None) | condition=None; stub etag_cache_page | Gọi view đã wrap với GET request | Gọi etag_cache_page với đúng timeout, request, handler=func | Đúng như kết quả mong đợi | **Pass** |
| `V2-162-BB-04` | Phân hoạch | request.method: P1 ('GET'); condition: P2 (True); tùy chọn đầy đủ | condition trả về True, truyền cache/key_prefix/server_timeout/headers | Gọi view đã wrap với GET request, *args, **kwargs | Gọi etag_cache_page với đầy đủ tham số ánh xạ | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_162_conditional_cache_page.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_162_conditional_cache_page.py
"""V2-162 (conditional_cache_page) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.method, condition, timeout, cache, key_prefix, server_timeout, headers
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.common.views import cache as cache_mod

from pretalx.common.views.cache import conditional_cache_page

def test_v2_162_bb_01_non_get_bypasses_cache_and_condition(monkeypatch):
    etag_stub = MagicMock(return_value="cached")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)
    cond = MagicMock(return_value=True)

    @conditional_cache_page(60, condition=cond)
    def view(request, slug):
        return f"direct:{slug}"

    req = SimpleNamespace(method="POST")
    assert view(req, "demo") == "direct:demo"
    cond.assert_not_called()
    etag_stub.assert_not_called()

def test_v2_162_bb_02_get_condition_false_bypasses_cache(monkeypatch):
    etag_stub = MagicMock(return_value="cached")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    @conditional_cache_page(60, condition=lambda request, *a, **kw: False)
    def view(request, slug):
        return f"direct:{slug}"

    req = SimpleNamespace(method="GET")
    assert view(req, "demo") == "direct:demo"
    etag_stub.assert_not_called()

def test_v2_162_bb_03_get_no_condition_uses_etag_cache(monkeypatch):
    etag_stub = MagicMock(return_value="cached_resp")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    def raw_view(request):
        return "direct"

    wrapped = conditional_cache_page(120)(raw_view)
    req = SimpleNamespace(method="GET")

    assert wrapped(req) == "cached_resp"
    etag_stub.assert_called_once_with(
        120,
        cache_alias=None,
        key_prefix=None,
        server_timeout=None,
        request=req,
        request_args=(),
        request_kwargs={},
        handler=raw_view,
        headers=None,
    )

def test_v2_162_bb_04_get_condition_true_forwards_all_options(monkeypatch):
    etag_stub = MagicMock(return_value="cached_full")
    monkeypatch.setattr(cache_mod, "etag_cache_page", etag_stub)

    def raw_view(request, pk, flag=False):
        return "direct"

    wrapped = conditional_cache_page(
        30,
        cache="pages",
        key_prefix="pfx",
        condition=lambda request, pk, flag=False: True,
        server_timeout=300,
        headers={"X-Test": "1"},
    )(raw_view)

    req = SimpleNamespace(method="GET")
    assert wrapped(req, 99, flag=True) == "cached_full"
    etag_stub.assert_called_once_with(
        30,
        cache_alias="pages",
        key_prefix="pfx",
        server_timeout=300,
        request=req,
        request_args=(99,),
        request_kwargs={"flag": True},
        handler=raw_view,
        headers={"X-Test": "1"},
    )
```
