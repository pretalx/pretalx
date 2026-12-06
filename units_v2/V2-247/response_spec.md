# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-247` (`Command.build_cfp_stage`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/management/commands/create_test_event.py`

Dưới đây là đặc tả Input / Output của unit `Command.build_cfp_stage` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-247 `Command.build_cfp_stage`
`common/management/commands/create_test_event.py:168-229` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| số ngẫu nhiên | môi trường (Faker, `random`) | int | số bài talk 40–65; số workshop 13–20; số diễn giả từ tổng/1.8 đến tổng/1.1; số liên kết thêm 5–15 |
| hạn chót CfP | DB | datetime | trước hoặc sau thời điểm hiện tại |
| thời điểm hiện tại | môi trường | datetime | — |
| loại bài `talk`, `workshop` | DB | `SubmissionType` | phải tồn tại |

**Output** (dữ liệu được tạo trong DB)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tạo 53–85 bài: số talk và workshop như đã chọn ngẫu nhiên, thứ tự xáo trộn |
| Luôn luôn | Tạo số diễn giả như đã chọn; một số diễn giả có nhiều bài |
| Luôn luôn | Thời điểm nộp không muộn hơn `min(hiện tại, hạn chót)`: khoảng 10% trong 7–20 ngày trước mốc đó, 5% trong 3–7 ngày, 5% trong 1–3 ngày, phần còn lại trong ngày cuối |
| Luôn luôn | Thêm 5–15 lần gán một diễn giả ngẫu nhiên vào một bài ngẫu nhiên |
| Thiếu loại bài `talk` hoặc `workshop` | Ngoại lệ `DoesNotExist` |
