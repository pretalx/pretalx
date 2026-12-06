# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-012` (`talk_card`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/views/ascii.py`

Dưới đây là đặc tả Input / Output của unit `talk_card` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-012 `talk_card`
`agenda/views/ascii.py:41-108` · hàm (generator) · V(G) 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `talk` | tham số | `TalkSlot` | có `submission`; không có `submission` (slot khác như giải lao) |
| `talk.duration` | DB | int (phút) | quyết định chiều cao thẻ `h = duration // 5 - 1`. Các ngưỡng của `h`: ≤ 4 / > 4; ≤ 5 / > 5 |
| tiêu đề | DB | str | lấy `submission.title`, hoặc `description` nếu không có bài. Ngắn (vừa số dòng tối đa); dài hơn số dòng tối đa |
| tên diễn giả | DB | str | rỗng; ngắn; dài hơn độ rộng |
| `submission.content_locale` | DB | str | mã ngôn ngữ |
| `col_width` | tham số | int | độ rộng cột; vùng chữ = `col_width - 4` |

**Output**

Kết quả là dãy chuỗi, mỗi chuỗi dài `col_width` ký tự (không tính mã màu ANSI). Tổng số dòng là `h + 1` khi nội dung không vượt quá chiều cao.

| Điều kiện | Kết quả |
|---|---|
| `h > 4` | Dòng đầu là dòng trống |
| Luôn luôn | Các dòng tiêu đề, in đậm, ngắt theo vùng chữ. Số dòng tiêu đề tối đa là 1 nếu `h ≤ 5`, ngược lại là `h - 4` |
| Tiêu đề dài hơn số dòng tối đa | Dòng tiêu đề cuối chứa phần còn lại, bị cắt và kết thúc bằng `…` |
| Còn hơn 2 dòng sau tiêu đề | Thêm một dòng trống |
| Có bài, có tên diễn giả, còn ≤ 3 dòng sau tiêu đề | Một dòng chứa tên diễn giả (màu vàng) và mã ngôn ngữ ở cuối dòng. Tên dài hơn `vùng chữ - 4` bị cắt kèm `…` |
| Có bài, có tên diễn giả, còn > 3 dòng sau tiêu đề | Dòng tên diễn giả (cắt kèm `…` nếu dài hơn vùng chữ); thêm dòng trống nếu còn > 4 dòng; rồi dòng mã ngôn ngữ căn phải |
| Có bài, tên diễn giả rỗng | Chỉ dòng mã ngôn ngữ căn phải |
| Không có bài | Không có dòng diễn giả và dòng ngôn ngữ |
| Luôn luôn | Lấp dòng trống cho đủ chiều cao |

**Tùy chọn**
- Mục đích: dựng thẻ ASCII cho một bài trong lịch dạng văn bản.
- Ký tự điều khiển trong tiêu đề và tên được loại bỏ trước khi hiển thị.
