# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-078` (`markdown_engine`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/templatetags/rich_text.py`

Dưới đây là đặc tả Input / Output của unit `markdown_engine` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-078 `markdown_engine`
`common/templatetags/rich_text.py:278-339` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| (không tham số trực tiếp) | lời gọi `markdown_engine()` | — | gọi mới (cache trống) hoặc gọi lại (đã cache qua `@cache`) |
| `lines` (truyền vào `BreaklessListPreprocessor.run(lines)` trên engine trả về) | tham số phương thức nội bộ | list[str] | rỗng `[]`; dòng văn bản thường; dòng trống/chỉ khoảng trắng; dòng mục danh sách khớp `LIST_INTERRUPT_RE` (`^ {0,3}(?:[*+-]\|1\.)[ ]+\S`); nhiều dòng danh sách liên tiếp |
| `text` (truyền vào `engine.reset().convert(text)`) | tham số `Markdown.convert` | str | văn bản chứa `~~strikethrough~~`, danh sách không có dòng trống phía trước, văn bản thường |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Gọi `markdown_engine()` | Trả về đối tượng `markdown.Markdown` dùng chung (`@cache`), đã đăng ký `strikethrough` inline pattern và `breakless_lists` preprocessor cùng các extension chuẩn |
| `lines` chứa dòng khớp `LIST_INTERRUPT_RE` khi `previous_was_list_item == False` | Chèn `""` ngay trước dòng đó, đặt `previous_was_list_item = True` và giữ nguyên dòng |
| `lines` chứa dòng khớp `LIST_INTERRUPT_RE` liên tiếp (`previous_was_list_item == True`) | Không chèn thêm `""` giữa các mục danh sách liền kề |
| `lines` chứa dòng trống/chỉ khoảng trắng (`not line.strip()`) | Đặt lại `previous_was_list_item = False` và giữ nguyên dòng |
| `lines` chứa dòng văn bản thường không khớp `LIST_INTERRUPT_RE` | Giữ nguyên dòng và giữ nguyên trạng thái `previous_was_list_item` |
| `engine.reset().convert("~~text~~")` | Sinh thẻ `<del>text</del>` |
