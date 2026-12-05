# V2-091 · `User.get_speaker` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 207–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_091_User_get_speaker.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self._speakers``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.speaker_cache``, ``self.profiles``, ``create``, ``origin``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self._speakers`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(self._speakers)`: `0` (Cận biên `1-1`), `1` (Biên), `2` (Cận biên `1+1`) | Xét biên mạnh (OFAT) |
| ``self.speaker_cache`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self.profiles`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``create`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``origin`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-091-BB-07 | Cận biên | `len(self._speakers) == 0` (`1 - 1`, P4) | `self._speakers=[]`, `profiles` trả về `db_spk` | `User.get_speaker(self, event(pk=10))` | Bỏ qua `_speakers`, truy vấn `self.profiles` và trả về `db_spk` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-08 | Biên | `len(self._speakers) == 1` (biên đúng `== 1`, P2) | `self._speakers=[prefetched(event_id=10)]` | `User.get_speaker(self, event(pk=10))` | Dùng trực tiếp `prefetched`, lưu vào `speaker_cache[10]`, không truy vấn `self.profiles` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-09 | Cận biên | `len(self._speakers) == 2` (`1 + 1`, P4) | `self._speakers=[spk1(event_id=10), spk2(event_id=11)]`, `profiles` trả về `db_spk` | `User.get_speaker(self, event(pk=10))` | Bỏ qua `_speakers` do `len != 1`, truy vấn `self.profiles` và trả về `db_spk` | Đúng như kết quả mong đợi | Pass |
