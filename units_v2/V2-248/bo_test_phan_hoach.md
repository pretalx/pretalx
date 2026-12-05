# V2-248 · `prompt_nonempty` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/management/commands/init.py` (dòng 29–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_248_prompt_nonempty.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `prompt` | P1: chuỗi không rỗng (vd `"Email: "`); P2: chuỗi rỗng `""` | không có | không có biên số – chỉ phân hoạch |
| dữ liệu nhập từ `input()` | P1: lần đầu không rỗng (có hoặc không có khoảng trắng hai đầu) → trả về chuỗi đã `.strip()`; P2: lần đầu rỗng/chỉ khoảng trắng, lần sau không rỗng → nhắc lại rồi trả về | P3: lần đầu rỗng, lần nhập lại chỉ gồm khoảng trắng `"   "` (NGHI LỖI: dòng 32 thiếu `.strip()`) | số lần lặp `while`: 0 lần (hợp lệ ngay), 1 lần (rỗng 1 lần), 2 lần (rỗng 2 lần); độ dài chuỗi sau `.strip()`: 0 vs 1 ký tự |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-248-BB-01 | `prompt`: P1; `input()`: P1 | Giả lập `builtins.input` trả về `"  admin@example.com  "` | `prompt_nonempty("Email: ")` | Trả về `"admin@example.com"`, gọi `input` đúng 1 lần với `"Email: "` | Đúng như kết quả mong đợi | Pass |
| V2-248-BB-02 | `prompt`: P2; `input()`: P1 | Giả lập `builtins.input` trả về `"ok"` | `prompt_nonempty("")` | Trả về `"ok"`, gọi `input` đúng 1 lần với `""` | Đúng như kết quả mong đợi | Pass |
| V2-248-BB-03 | `prompt`: P1; `input()`: P2 | Giả lập `builtins.input` trả về lần lượt `["   ", "pretalx"]` | `prompt_nonempty("Name: ")` | Trả về `"pretalx"`, gọi `input` 2 lần (lần 2 với chuỗi nhắc bắt buộc) | Đúng như kết quả mong đợi | Pass |
| V2-248-BB-04 | `prompt`: P1; `input()`: P3 | Giả lập `builtins.input` trả về lần lượt `["", "   ", "valid"]` | `prompt_nonempty("Name: ")` | Mong đợi bỏ qua `"   "` và trả về `"valid"`; thực tế dòng 32 thiếu `.strip()` nên trả về `"   "` [NGHI LỖI] | XFAIL (NGHI LỖI: dòng 32 thiếu `.strip()` khi nhập lại nên chuỗi chỉ gồm khoảng trắng vẫn thoát vòng lặp) | XFAIL |
