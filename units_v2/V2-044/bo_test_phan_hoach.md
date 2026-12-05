# V2-044 · `CfPFlow.get_config` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 67–80)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_044_CfPFlow_get_config.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``data``, ``json_compat``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``data``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data` | P1: `str` JSON hợp lệ biểu diễn `dict` có `steps` là `dict`; P2: `dict` có `steps` là `dict`; P3: `dict` có `steps` không phải `dict` hoặc thiếu `steps`; P4: chuỗi rỗng `""` hoặc giá trị không phải `dict` (`None`, `list`, JSON `"[1,2]"`) → trả về `{}` | P5: `str` không rỗng sai cú pháp JSON → `JSONDecodeError` | độ dài `str` (0 vs `"{}"`), số phần tử trong `data["steps"]` (0, 1, 2) |
| `json_compat` | P1: `False` (giữ nguyên dict); P2: `True` (chuyển qua `json_roundtrip`) | — | không có biên (`bool`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-044-BB-01 | data: P1; json_compat: P1 | `self._get_step_config_from_data` trả về `{"parsed": v}` | `data='{"steps": {"info": {"title": "A"}}}', json_compat=False` | Trả về `{"steps": {"info": {"parsed": {"title": "A"}}}}` | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-02 | data: P2; json_compat: P2 | `self._get_step_config_from_data` trả về `{"k": 1}` | `data={"steps": {"s1": 1}}, json_compat=True` | Trả về `{"steps": {"s1": {"k": 1}}}` đã qua `json_roundtrip` | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-03 | data: P3; json_compat: P1 | `self` hợp lệ | `data={"steps": ["invalid"]}, json_compat=False` | Trả về `{"steps": {}}` | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-04 | data: P4 (không phải dict); json_compat: P1 | `self` hợp lệ | `data=None, json_compat=False` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-05 | data: P4 (JSON list); json_compat: P1 | `self` hợp lệ | `data='[1, 2]', json_compat=False` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-044-BB-06 | data: P5 (JSON lỗi); json_compat: P1 | `self` hợp lệ | `data='{invalid', json_compat=False` | Ném `json.JSONDecodeError` | Đúng như kết quả mong đợi | Pass |
