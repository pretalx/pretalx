# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-093` (`guess_schedule_version`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/domain/release.py`

Dưới đây là đặc tả Input / Output của unit `guess_schedule_version` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-093 `guess_schedule_version`
`schedule/domain/release.py:26-40` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event.current_schedule` | thuộc tính tham số `event` | Schedule \| None | `None` (chưa phát hành lịch nào); đối tượng có thuộc tính `.version` |
| `event.current_schedule.version` | thuộc tính tham số `event` | str | chuỗi chứa dấu phân cách (`,`, `.`, `-`, `_`) có hậu tố số hoặc không phải số; chuỗi thuần chữ số không có dấu phân cách; chuỗi chữ/rỗng không phải số |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event.current_schedule` là `None`/falsy | Trả về `"0.1"` |
| `version` chứa ít nhất 1 dấu phân cách theo thứ tự ưu tiên `,`, `.`, `-`, `_` và phần sau dấu phân cách cuối cùng là chữ số | Tăng phần số lên `+1` và trả về `prefix + separator + new_number` |
| `version` không chứa dấu phân cách nào và là chuỗi chữ số | Tăng giá trị số lên `+1` và trả về chuỗi số mới (ghi chú: mã hiện tại bị rò biến vòng lặp `separator="_"` nên trả về `"_" + new_number`) |
| Phần hậu tố (hoặc cả `version` khi không có dấu phân cách) không phải chữ số | Trả về `""` |
