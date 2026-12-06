# Kiểm thử Hộp đen hợp nhất — V2-093 (`guess_schedule_version`)

- **File nguồn:** `src/pretalx/schedule/domain/release.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_093_guess_schedule_version.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Phiên bản lịch hiện tại (`event.current_schedule.version`) | Độ dài chuỗi (bước nhảy 1 ký tự) | `"1.2"` | độ dài chuỗi/hậu tố: `0` (`""`, `"1."`, không thể < 0), `1` (`"0"`, `"1.0"`, cận biên `0+1`); giá trị hậu tố `0` (`"1.0"`), `9` (`"0.9"`→`"0.10"`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lịch phát hành hiện tại (`event.current_schedule`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Lịch phát hành hiện tại (`event.current_schedule`) | P1: None → "0.1"; P2: có lịch hiện tại (.version) | — |
| Phiên bản lịch hiện tại (`event.current_schedule.version`) | P1: chứa dấu phân cách (,, ., -, _) và hậu tố chữ số → tăng hậu tố lên +1; P2: chứa dấu phân cách nhưng hậu tố không phải số → ""; P3: thuần chữ số không dấu phân cách → tăng +1; P4: không dấu phân cách và không phải số / chuỗi rỗng → "" | — |

## 3. Bảng Test Case Hộp đen hợp nhất (13 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-093-BB-01` | Phân hoạch | current_schedule: P1 (None) | event.current_schedule=None | guess_schedule_version(event) | "0.1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-02` | Phân hoạch | current_schedule: P2; version: P1 (dấu .) | version="1.2" | guess_schedule_version(event) | "1.3" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-03a` | Phân hoạch | current_schedule: P2; version: P1 (dấu ,) | version="1,4" | guess_schedule_version(event) | "1,5" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-03b` | Phân hoạch | current_schedule: P2; version: P1 (dấu -) | version="v1-9" | guess_schedule_version(event) | "v1-10" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-03c` | Phân hoạch | current_schedule: P2; version: P1 (dấu _) | version="rel_2" | guess_schedule_version(event) | "rel_3" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-04` | Phân hoạch | current_schedule: P2; version: P2 (hậu tố không phải số) | version="1.alpha" | guess_schedule_version(event) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-05` | Phân hoạch | current_schedule: P2; version: P3 (thuần chữ số, không dấu phân cách) | version="5" | guess_schedule_version(event) | Mong đợi "6"; thực tế trả về "_6" do biến separator giữ giá trị cuối "_" sau vòng lặp for [NGHI LỖI] | XFAIL (NGHI LỖI: biến vòng lặp separator bị rò thành "_" khi không có dấu phân cách) | **XFAIL** |
| `V2-093-BB-06` | Phân hoạch | current_schedule: P2; version: P4 (chữ, không dấu phân cách) | version="draft" | guess_schedule_version(event) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-07` | Biên | len(version) == 0 (chuỗi rỗng "", P4) | event.current_schedule.version="" | guess_schedule_version(event) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-08` | Cận biên | len(version) == 1 (0 + 1, "0", thuần số biên 0, P3) | event.current_schedule.version="0" | guess_schedule_version(event) | Mong đợi "1"; thực tế "_1" do rò biến separator="_" [NGHI LỖI] | XFAIL (NGHI LỖI: trả về "_1" thay vì "1") | **XFAIL** |
| `V2-093-BB-09` | Biên | Độ dài hậu tố sau dấu . bằng 0 ("1.", P2) | event.current_schedule.version="1." | guess_schedule_version(event) | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-10` | Cận biên | Độ dài hậu tố sau dấu . bằng 1 (0 + 1, giá trị số biên 0, "1.0", P1) | event.current_schedule.version="1.0" | guess_schedule_version(event) | "1.1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-093-BB-11` | Cận biên | Hậu tố số 9 (tăng số chữ số 1 → 2, "0.9", P1) | event.current_schedule.version="0.9" | guess_schedule_version(event) | "0.10" | Đúng như kết quả mong đợi | **Pass** |
