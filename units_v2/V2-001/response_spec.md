# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-001` (`copy_event_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/domain/event.py`

Dưới đây là đặc tả Input / Output của unit `copy_event_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-001 `copy_event_data`
`event/domain/event.py:153-336` · hàm · V(G) 21

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | sự kiện đích; có / chưa có phòng |
| `source` | tham số | `Event` | sự kiện nguồn với cấu hình và dữ liệu |
| `skip_attributes` | tham số | tập tên thuộc tính hoặc `None` | — |
| `teams` | tham số | iterable `Team` | rỗng; có (giới hạn track có / không trong nguồn) |
| dữ liệu nguồn | DB | — | liên kết, mẫu thư (tự tạo / không), loại bài (có loại mặc định), track, tag, phòng (hiển thị / ẩn) và lịch rảnh, câu hỏi và lựa chọn, thông tin diễn giả, giai đoạn review (có / không có ngày), hạng mục điểm, cài đặt (giá trị `file://` / khác), tùy chọn người dùng, CfP |

**Output** (sự kiện đích được ghi đè)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | 14 thuộc tính cấu hình (ngôn ngữ, màu, múi giờ, email, plugin, cờ tính năng, các nhóm cài đặt, văn bản trang chủ / nổi bật) được chép, trừ thuộc tính trong `skip_attributes` |
| Luôn luôn | Chép liên kết bổ sung, track, tag, câu hỏi (kèm lựa chọn, track, loại bài theo bản mới), thông tin diễn giả, tùy chọn người dùng |
| Luôn luôn | Mẫu thư của đích bị xóa; chép mẫu thư không tự tạo của nguồn |
| Luôn luôn | Loại bài của đích (trừ loại mặc định) bị xóa; chép loại bài của nguồn; loại mặc định của nguồn thành mặc định của đích, loại mặc định cũ bị xóa |
| Có `teams` | Mỗi nhóm được thêm sự kiện đích; giới hạn track được ánh xạ sang track mới (track không ánh xạ được bị bỏ) |
| Đích chưa có phòng | Chép các phòng hiển thị của nguồn và lịch rảnh, dời theo độ lệch ngày bắt đầu |
| Luôn luôn | Giai đoạn review của đích bị xóa; chép từ nguồn, ở trạng thái không kích hoạt, ngày (nếu có) dời theo độ lệch |
| Luôn luôn | Hạng mục điểm của đích bị xóa; chép từ nguồn kèm điểm và track |
| Luôn luôn | Chép cài đặt trừ giá trị `file://`; chép dữ liệu CfP (trừ `skip_attributes`) |
| Luôn luôn | Gửi tín hiệu sao chép sự kiện kèm các bảng ánh xạ; khởi tạo phần còn thiếu của sự kiện đích |
| Câu hỏi / thông tin tham chiếu track hoặc loại không được chép | `KeyError` |
