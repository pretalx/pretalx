# V2-216 · `PretalxViewSetMixin.get_serializer_context` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/mixins.py` (dòng 51–57)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_216_PretalxViewSetMixin_get_serializer_context.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.event``, ``self.request.GET["lang"]``, ``self.api_version``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.event` | P1: có `event` với danh sách `locales`; P2: `None` | — | không có biên số – chỉ phân hoạch |
| `self.request.GET["lang"]` | P1: có giá trị thuộc `self.event.locales` (ví dụ `"de"`); P2: không có hoặc rỗng (`None`, `""`); P3: có giá trị nhưng không thuộc `self.event.locales` (ví dụ `"fr"`) | — | không có biên số – chỉ phân hoạch |
| `self.api_version` | P1: chuỗi phiên bản (ví dụ `"v1"`) hoặc `None` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-216-BB-01 | event: P1; lang: P1; api_version: P1 | `event.locales=["en", "de"]`, `api_version="v1"`, `GET={"lang": "de"}` | `view.get_serializer_context()` | `context` chứa `"api_version": "v1"` và `"override_locale": "de"` | Đúng như kết quả mong đợi | Pass |
| V2-216-BB-02 | event: P1; lang: P2; api_version: P1 | `event.locales=["en", "de"]`, `api_version="v1"`, `GET={}` | `view.get_serializer_context()` | `context` chứa `"api_version": "v1"`, không có `"override_locale"` | Đúng như kết quả mong đợi | Pass |
| V2-216-BB-03 | event: P1; lang: P3; api_version: P1 | `event.locales=["en", "de"]`, `api_version="v1"`, `GET={"lang": "fr"}` | `view.get_serializer_context()` | `context` chứa `"api_version": "v1"`, không có `"override_locale"` | Đúng như kết quả mong đợi | Pass |
| V2-216-BB-04 | event: P2; lang: P1; api_version: P1 | `event=None`, `api_version="v1"`, `GET={"lang": "en"}` | `view.get_serializer_context()` | `context` chứa `"api_version": "v1"`, không có `"override_locale"` | Đúng như kết quả mong đợi | Pass |
