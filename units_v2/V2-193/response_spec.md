# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-193` (`search_speakers`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/queries/submission.py`

Dưới đây là đặc tả Input / Output của unit `search_speakers` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-193 `search_speakers`
`submission/domain/queries/submission.py:81-88` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `qs` | tham số | QuerySet | đối tượng hỗ trợ `.alias(**aliases).filter(filters)` |
| `query` | tham số | str | chuỗi tìm kiếm bất kỳ (không rỗng hoặc rỗng `""`) |
| `prefix` | tham số | str | tiền tố quan hệ ORM (mặc định `""`, hoặc chuỗi như `"speakers__"`) |
| `include_email` | tham số | bool | `True` (mặc định, tìm cả tên và email) hoặc `False` (chỉ tìm tên) |
| `or_q` | tham số | Q \| None | `None` (mặc định, khởi tạo `Q()`) hoặc biểu thức `Q` ban đầu để ghép OR |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `include_email=True` | Gắn alias `search_speaker_name` và `search_speaker_email` (theo `prefix`), lọc `qs` bằng `(or_q hoặc Q()) \| Q(search_speaker_name__icontains=query) \| Q(search_speaker_email__icontains=query)` |
| `include_email=False` | Chỉ gắn alias `search_speaker_name` (theo `prefix`), lọc `qs` bằng `(or_q hoặc Q()) \| Q(search_speaker_name__icontains=query)` |
