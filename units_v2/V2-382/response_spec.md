# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-382` (`delete_review`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/review.py`

Dưới đây là đặc tả Input / Output của unit `delete_review` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-382 `delete_review`
`submission/domain/review.py:24-29` · hàm · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `review` | tham số | `Review` | đối tượng đánh giá có `review.answers.all()` (0 hoặc ≥ 1 `Answer`) và `review.delete(log_kwargs=...)` |
| `person` | tham số từ khóa (mặc định `None`) | `User \| None` | `None`; đối tượng người dùng thực hiện xóa |

**Output**: `None` (tác dụng phụ trong `transaction.atomic()`)

| Điều kiện | Kết quả |
|---|---|
| `review.answers.all()` rỗng | Không xóa `answer` nào; gọi `review.delete(log_kwargs={"person": person, "orga": True})` trong `transaction.atomic()` |
| `review.answers.all()` có ≥ 1 `answer` | Xóa từng `answer` bằng `answer.delete(skip_log=True)` theo thứ tự, sau đó gọi `review.delete(log_kwargs={"person": person, "orga": True})` trong `transaction.atomic()` |
