# U035 · `orga_events` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/context_processors.py` (dòng 23–82)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U035_orga_events.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `request.path`, `phản hồi signal nav_event`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `request.user`, `request.event`, `request.path so với nav_settings[*]['url']`, `event.custom_domain`, `quyền + event.is_public`, `request.session['child_session_<pk>']`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `request.path` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | tiền tố chuỗi: '/orga' (thiếu 1 ký tự), '/orga/' (đúng mốc), '/orga/event/' (nom) | Xét biên mạnh (OFAT) |
| `phản hồi signal nav_event` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử list: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `request.user` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `request.event` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `request.path so với nav_settings[*]['url']` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `event.custom_domain` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `quyền + event.is_public` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `request.session['child_session_<pk>']` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U035-BB-11 | Biên | request.path: '/orga/' (đúng mốc) | user đã đăng nhập; request không có event; không receiver nav_global | orga_events(request) với request.path='/orga/' | Coi là trang orga: trả về {'settings': settings, 'nav_global': []} | Đúng như kết quả mong đợi | Pass |
| U035-BB-12 | Cận biên | request.path: '/orga' (thiếu '/') | user đã đăng nhập, có event | orga_events(request) với request.path='/orga' | Trả về {} – không coi là trang orga | Đúng như kết quả mong đợi | Pass |
