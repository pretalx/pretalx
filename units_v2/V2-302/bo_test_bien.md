# U354 · `deliver_payload` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 202–238)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U354_deliver_payload.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `to (sau filter_recipients)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `event`, `backend.send_messages`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `to (sau filter_recipients)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số địa chỉ: 0, 1 | Xét biên mạnh (OFAT) |
| `event` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `backend.send_messages` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U354-BB-05 | Biên | to: 0 | DEBUG=False, backend smtp | to='x@example.com', event=None, subject='S', body='B', html=None | Return None; resolve_envelope/build_message/send_messages không được gọi | Đúng như kết quả mong đợi | Pass |
| U354-BB-06 | Cận biên | to: 1 địa chỉ (ngay trên biên 0); event P1 | mock backend | to='a@pretalx.org', event=None | build_message gọi với to=['a@pretalx.org'], sender từ resolve_envelope(None,...); backend.send_messages([email]) gọi 1 lần | Đúng như kết quả mong đợi | Pass |
