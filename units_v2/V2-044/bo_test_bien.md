# V2-044 · `CfPFlow.get_config` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 67–80)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_044_CfPFlow_get_config.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``data``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``json_compat``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``data`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `str` (0 vs `"{}"`), số phần tử trong `data["steps"]` (0, 1, 2) | Xét biên mạnh (OFAT) |
| ``json_compat`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-044-BB-07 | Biên | `data` chuỗi độ dài 0 (`""`) | `self` hợp lệ | `data="", json_compat=False` | Trả về `{}` (không gọi `json.loads`) | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-08 | Cận biên | `data` chuỗi JSON dict rỗng `"{}"` (độ dài 2, 0 key) | `self` hợp lệ | `data="{}", json_compat=False` | Trả về `{"steps": {}}` | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-09 | Biên | `data["steps"]` có 0 phần tử (`{}`) | `self` hợp lệ | `data={"steps": {}}, json_compat=False` | Trả về `{"steps": {}}` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-10 | Cận biên | `data["steps"]` có 1 phần tử | `self._get_step_config_from_data` trả về `v` | `data={"steps": {"s1": 1}}, json_compat=False` | Trả về `{"steps": {"s1": 1}}` (vòng lặp 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-11 | Cận biên | `data["steps"]` có 2 phần tử | `self._get_step_config_from_data` trả về `v` | `data={"steps": {"s1": 1, "s2": 2}}, json_compat=False` | Trả về `{"steps": {"s1": 1, "s2": 2}}` (vòng lặp 2 lần) | Đúng như kết quả mong đợi | Pass |
