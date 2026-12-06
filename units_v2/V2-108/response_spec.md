# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-108` (`datetimerange`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/templatetags/datetimerange.py`

Dưới đây là đặc tả Input / Output của unit `datetimerange` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-108 `datetimerange`
`common/templatetags/datetimerange.py:48-74` · hàm (filter template) · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start` | tham số | `datetime` hoặc rỗng | — |
| `end` | tham số | `datetime` hoặc rỗng | rỗng; cùng ngày với `start` (theo múi giờ hiện tại); khác ngày |
| múi giờ hiện tại | môi trường | tz | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cả hai rỗng | `""` |
| Không có `end` | Ngày giờ ngắn của `start` |
| Cùng ngày | `<span class="timerange-block">ngày giờ bắt đầu–giờ kết thúc</span>` (dấu `–` không khoảng trắng) |
| Khác ngày | `<span class="timerange-block">ngày giờ bắt đầu – ngày giờ kết thúc</span>` |
