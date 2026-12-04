# Nhật ký sửa bảng test case sau khi chạy pytest

Bảng test case được lập bằng cách đọc mã nguồn và dự đoán kết quả. Khi viết pytest và chạy thật, có những TC mà bảng ghi sai: sai giá trị, sai tên thuộc tính, hoặc tiền điều kiện không dựng được. Với các TC này, mã nguồn được đọc lại để xác nhận mã chạy đúng, rồi sửa bảng cho khớp. Mã nguồn không bị sửa.

Trường hợp ngược lại, bảng đúng nhưng mã sai, thì bảng giữ nguyên kết quả mong đợi, có ghi chú `[NGHI LỖI: ...]`, và test tương ứng được đánh dấu `xfail`.

Các file đã sửa nằm trong `theo_lo/testcase/`. Các bảng tổng (CSV, Excel) đã được xuất lại.

## 1. TC bảng ghi sai, đã sửa theo hành vi thật (28 TC)

| Lô | Mã TC | Cột đã sửa | Lý do |
|---|---|---|---|
| api_schedule | U048-BB-02 | Tiền điều kiện | pretalx không có trạng thái submission `deleted`; dùng `withdrawn`. |
| api_schedule | U004-BB-03 | Tiền điều kiện | Cột `default_duration` của submission type là NOT NULL, không thể là None; dùng `0`, cùng lớp "duration falsy". |
| api_schedule | U175-BB-04 | Kết quả mong đợi | Thêm ghi chú NGHI LỖI: `TalkSlot.real_end` ném TypeError khi end=None và duration=None. |
| cfp_agenda_person | U148-BB-01 | Kết quả mong đợi | `show_avatar = avatar_url and cfp.request_avatar` nên trả `True`, không phải chính `avatar_url`. |
| cfp_agenda_person | U129-BB-01, U129-BB-02 | Kết quả mong đợi | label và help_text được lưu dạng chuỗi đa ngôn ngữ (i18n), không phải chuỗi thường. |
| cfp_agenda_person | U313-BB-02 | Kết quả mong đợi | `#signup` nằm trong tham số `next` nên bị mã hoá thành `%23signup`. |
| cfp_agenda_person | U001-BB-03 | Kết quả mong đợi | Với `read_only=True`, mọi field bị disabled nên dữ liệu POST bị bỏ qua: availabilities không báo lỗi và không có bước copy dữ liệu. |
| common_misc | U341-BB-03 | Kết quả mong đợi | Có 2 khoảng trắng trước `#` nên Python-Markdown không coi là tiêu đề, kết quả vẫn còn `#`. |
| common_misc | U134-BB-06 | Tiền điều kiện, Kết quả mong đợi | `pretalx.a` và `pretalx.z` không thuộc `CORE_MODULES`; đổi thành `pretalx.common.a` và `pretalx.common.z`. |
| common_tables_forms | U325-BB-07 | Đầu vào | cssutils chấp nhận `'body{'` (khối chưa đóng vẫn hợp lệ); đổi sang `'body{color:}'` để gây lỗi. |
| common_tables_forms | U270-BB-10 | Lớp/biên, Đầu vào | Europe/Berlin năm 0001 dùng giờ địa phương LMT +0:53:28 chứ không phải +1:00; biên thật là `00:53:27`. |
| common_tables_forms | U270-BB-07 | Kết quả mong đợi | Cùng lý do LMT: giá trị UTC là `00:06:32`, không phải `00:00:00`. |
| common_tables_forms | U156-BB-04 | Kết quả mong đợi | Thêm ghi chú NGHI LỖI: `_apply_initials` ghi `"True"` nhưng `BooleanFilter.parse` không nhận chuỗi này. |
| common_tables_forms | U137-BB-03 | Tiền điều kiện, Kết quả mong đợi | Rule thật cần đối tượng Submission; giả lập `user.has_perm` để kiểm tra đúng tên quyền được hỏi. |
| common_tables_forms | U033-BB-04 | Tiền điều kiện, Kết quả mong đợi | Submission không có trường `speaker`; dùng `speakers__name`. |
| common_views_mw | U328-BB-03 | Kết quả mong đợi | URL đúng là `/orga/reauth/`, và `quote` giữ nguyên dấu `/` trong `next`. |
| common_views_mw | U278-BB-01 | Kết quả mong đợi | `get_next_url` nối các tham số GET còn lại vào sau URL `next`: `'/orga/x/?back=%2Forga%2Fy%2F'`. |
| mail_event | U244-BB-01 | Kết quả mong đợi | Form không có thuộc tính `locales`; danh sách ngôn ngữ nằm ở `widget.enabled_locales` của trường i18n. |
| mail_event | U097-BB-01, U097-BB-07 | Tiền điều kiện, Kết quả mong đợi | Khi `to` rỗng mà không có người nhận nào, form báo lỗi; bổ sung tiền điều kiện có sẵn 1 `to_speakers`. |
| orga_a | U099-BB-02 | Đầu vào | `get_next_url` đọc `next` từ query string, không đọc từ dữ liệu POST. |
| orga_a | U377-BB-02 | Tiền điều kiện | `_build_form` đưa mọi category vào form; dựng ReviewForm trực tiếp với `categories=[C1]`. |
| orga_b | U214-BB-03 | Kết quả mong đợi | Với user đã đăng nhập, `permission_denied` raise Http404, không trả 403 hay redirect. |
| orga_b | U371-BB-01, U371-BB-04, U371-BB-05 | Đầu vào | `AccessCodeView.detail_is_update=True` nên trang chi tiết dùng action `update`, không phải `detail`. |
| submission | U125-BB-03 | Tiền điều kiện | `value_n1=None` không qua validation vì trường là bắt buộc; bỏ ràng buộc required trong tiền điều kiện. |

## 2. TC đang xfail nhưng bảng chưa có ghi chú NGHI LỖI (5 TC, đã thêm ghi chú)

| Lô | Mã TC | Lỗi nghi ngờ trong mã nguồn |
|---|---|---|
| cfp_agenda_person | U202-BB-05 | `BaseCfPStep.__init__` gán `request=None` nên `hasattr(self, 'request')` luôn True; truy cập `self.request.method` ném AttributeError. |
| cfp_agenda_person | U384-BB-04 | `render_markdown` giữ nguyên thẻ `<b>` nên `validate_username` không chặn HTML như thông điệp mô tả. |
| common_views_mw | U034-BB-04 | `etag_cache_page` truyền chuỗi alias vào `get_cache_key(cache=...)` vốn cần đối tượng cache. |
| common_views_mw | U034-BB-10 | Client nhận `max-age=1` thay vì 60 như docstring mô tả. |
| submission | U111-BB-04 | Instance chưa có submission_type thì truy cập FK ném RelatedObjectDoesNotExist. |

## 3. Ghi chú NGHI LỖI nhưng test vẫn pass

Một số TC có ghi chú `[NGHI LỖI]`, ví dụ U278-BB-02 (open redirect qua tham số `back`), U139-BB-06, U004-BB-02, U297-BB-07, U122-BB-05, U055-BB-05/09 và U099-BB-06. Ở các TC này, cột Kết quả mong đợi đã mô tả đúng hành vi hiện tại của mã, còn ghi chú chỉ nêu rằng hành vi đó đáng ngờ về mặt thiết kế. Vì vậy test pass và không bị đánh dấu xfail.
