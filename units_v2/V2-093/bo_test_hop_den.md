# Bộ kiểm thử Hộp đen hợp nhất — V2-093 (`guess_schedule_version`)

- **File nguồn:** `src/pretalx/schedule/domain/release.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_093_guess_schedule_version.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `event.current_schedule.version` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài chuỗi/hậu tố: `0` (`""`, `"1."`) và `1` (`"0"`, `"1.0"`); giá trị số hậu tố `0`, `1`, `9`→`10`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event.current_schedule`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.current_schedule` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None → "0.1"; P2: có lịch hiện tại (.version) | — | Không có biên số – chỉ phân hoạch |
| `event.current_schedule.version` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: chứa dấu phân cách (,, ., -, _) và hậu tố là chữ số → tăng hậu tố lên +1; P2: chứa dấu phân cách nhưng hậu tố không phải chữ số → ""; P3: không có dấu phân cách và là chuỗi chữ số → tăng lên +1; P4: không có dấu phân cách và không phải chữ số / chuỗi rỗng → "" | — | độ dài chuỗi/hậu tố: `0` (`""`, `"1."`) và `1` (`"0"`, `"1.0"`); giá trị số hậu tố `0`, `1`, `9`→`10` |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-093-BB-01` | Phân hoạch | current_schedule: P1 (None) | event.current_schedule=None | guess_schedule_version(event) | "0.1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-02` | Phân hoạch | current_schedule: P2; version: P1 (dấu .) | version="1.2" | guess_schedule_version(event) | "1.3" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-03` | Phân hoạch | current_schedule: P2; version: P1 (dấu ,, -, _) | version="1,4" / "v1-9" / "rel_2" | guess_schedule_version(event) | "1,5" / "v1-10" / "rel_3" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-04` | Phân hoạch | current_schedule: P2; version: P2 (hậu tố không phải số) | version="1.alpha" | guess_schedule_version(event) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-05` | Phân hoạch | current_schedule: P2; version: P3 (thuần chữ số, không dấu phân cách) | version="5" | guess_schedule_version(event) | Mong đợi "6"; thực tế trả về "_6" do biến separator giữ giá trị cuối "_" sau vòng lặp for [NGHI LỖI] | XFAIL (NGHI LỖI: biến vòng lặp separator bị rò thành "_" khi không có dấu phân cách) | **XFAIL** |
| `V2-093-BB-06` | Phân hoạch | current_schedule: P2; version: P4 (chữ, không dấu phân cách) | version="draft" | guess_schedule_version(event) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-07` | Biên | len(version) == 0 (chuỗi rỗng "", P4) | event.current_schedule.version="" | guess_schedule_version(event) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-08` | Cận biên | len(version) == 1 (0 + 1, "0", thuần số biên 0, P3) | event.current_schedule.version="0" | guess_schedule_version(event) | Mong đợi "1"; thực tế "_1" do rò biến separator="_" [NGHI LỖI] | XFAIL (NGHI LỖI: trả về "_1" thay vì "1") | **XFAIL** |
| `V2-093-BB-09` | Biên | Độ dài hậu tố sau dấu . bằng 0 ("1.", P2) | event.current_schedule.version="1." | guess_schedule_version(event) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-10` | Cận biên | Độ dài hậu tố sau dấu . bằng 1 (0 + 1, giá trị số biên 0, "1.0", P1) | event.current_schedule.version="1.0" | guess_schedule_version(event) | "1.1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-11` | Cận biên | Hậu tố số 9 (tăng số chữ số 1 → 2, "0.9", P1) | event.current_schedule.version="0.9" | guess_schedule_version(event) | "0.10" | Đúng như kết quả mong đợi | **Pass** |
