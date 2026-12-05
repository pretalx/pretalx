# Unit v2 - danh sách đề xuất

Danh sách này được lọc từ mã nguồn `src/pretalx/` theo tiêu chí trong ảnh người dùng cung cấp.

- Chỉ chọn hàm khai báo trực tiếp ở cấp module; không chọn class, method, hàm lồng, hoặc tên private bắt đầu bằng `_`. Tên đặc biệt dạng `__dunder__` được giữ theo tiêu chí.
- Unit phải gọi được từ bên ngoài: mọi mục trong danh sách là hàm cấp module, có thể import và gọi trực tiếp từ driver.
- Điều kiện nhánh lấy từ `tools/whitebox/wb_cfg.py`: yêu cầu `V(G) >= 2`. Không dùng CC của Radon.
- Loại hàm có `noqa` hoặc `pragma: no cover` trong phạm vi mã hàm. CFG cũng dùng cấu hình loại trừ của `coverage.py`.
- Cột `independence_review_reason` ghi lý do chọn và `direct_call_sites` liệt kê các lời gọi cần người duyệt xem xét để quyết định stub/mock. Đây là tiêu chí cần duyệt thủ công; danh sách không khẳng định mọi lời gọi đều tự động cô lập được.
- Danh sách xếp theo `V(G)` giảm dần, sau đó theo đường dẫn/dòng/tên để kết quả ổn định.

Tệp chính: `unitv2_400.csv`. Thống kê đầy đủ: `unitv2_400_summary.json`. Mã `V2-001`–`V2-400` tạm thời để không trùng hồ sơ `U001`–`U400` cũ.
