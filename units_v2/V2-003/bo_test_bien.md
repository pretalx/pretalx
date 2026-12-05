# U001 · `SpeakerProfileForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 31–150)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U001_SpeakerProfileForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `is_orga & số named_locales`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `Input [self, event, name, with_email, essential_only, is_orga] → instance`, `with_email & essential_only`, `Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales)`, `tên khởi tạo`, `field_configuration`, `gợi ý biography`, `is_orga với internal_notes`, `bound & lỗi availabilities`, `read_only`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `is_orga & số named_locales` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số locale: 1, 2 | Xét biên mạnh (OFAT) |
| `Input [self, event, name, with_email, essential_only, is_orga] → instance` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `with_email & essential_only` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `Input [self, event, name, with_email, essential_only, is_orga] → fallback locale (user.locale thuộc event.locales)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `tên khởi tạo` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `field_configuration` | float / Decimal (2 chữ số thập phân) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `gợi ý biography` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `is_orga với internal_notes` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `bound & lỗi availabilities` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `read_only` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U001-BB-05 | Biên | is_orga & số named_locales: P1; fallback locale (user.locale thuộc event.locales): P1 (biên số locale=2) | event locales ['en','de'], user.locale='de' | SpeakerProfileForm(instance=p, event=E, is_orga=True) | locale.choices[0] == ('', 'Automatic (Deutsch)'), sau đó là named_locales; có 'internal_notes' | Đúng như kết quả mong đợi | Pass |
| U001-BB-06 | Cận biên | is_orga & số named_locales: P2 (cận biên số locale=1) | event chỉ 1 locale; profile có user | SpeakerProfileForm(instance=p, event=E, is_orga=True) | 'locale' bị bỏ | Đúng như kết quả mong đợi | Pass |
