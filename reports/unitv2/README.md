# Unit v2: 400 unit chọn theo định nghĩa của giáo trình

Danh sách được sinh hoàn toàn bằng script [`tools/select_units_v2.py`](../../tools/select_units_v2.py). Không có bước chọn tay. Chạy lại với cùng seed sẽ ra đúng danh sách này.

```powershell
.venv\Scripts\python.exe tools\select_units_v2.py
```

## Căn cứ trong giáo trình

| Nội dung | Vị trí trong giáo trình |
|---|---|
| Unit là hàm hoặc phương thức của một lớp, gọi được từ ngoài, là đơn thể thực thi độc lập | Mục 1.6, trang 20–21 |
| Khi kiểm thử đơn vị, các hàm được gọi thay bằng hàm giả (stub) để kiểm thử unit độc lập | Mục 10.2.3, trang 279 |
| C2 đo trên các điểm quyết định của đồ thị dòng điều khiển | Mục 6.3, trang 159 |
| Số đường đi V(G) = số đỉnh quyết định + 1 = số cạnh − số đỉnh + 2 | Mục 6.4, trang 162 |

## Năm tiêu chí

1. **Phạm vi.**
   - Lấy hàm khai báo trực tiếp ở cấp module và phương thức khai báo trực tiếp trong lớp.
   - Hàm lồng trong hàm được tính là một phần của hàm cha.
   - Bỏ tên private (bắt đầu bằng một dấu `_`) ở mọi cấp; giữ các tên đặc biệt `__dunder__`.
   - Thư mục và tệp nằm trong phạm vi theo đúng quy ước của `tools/count_testable_units.py`.
2. **Có ít nhất một điểm quyết định trên CFG** (V(G) ≥ 2), tính bằng `tools/whitebox/wb_cfg.py`. Không dùng CC của Radon.
   - Dòng bị cấu hình coverage của dự án loại trừ (`noqa`, `pragma: no cover`) thì không tính là điểm quyết định.
   - Nếu chính dòng `def` bị loại trừ thì coverage.py bỏ cả hàm, nên hàm đó cũng bị loại.
3. **Thực thi độc lập.**
   - Driver import và gọi được unit trực tiếp (cột `driver`).
   - Mọi lời gọi ra ngoài unit phải xác định được đối tượng để thay bằng hàm giả hoặc đối tượng giả.
   - Các lời gọi được liệt kê riêng cho từng unit, theo nhóm (cột `dependencies`):

     | Nhóm | Cách xử lý khi viết test |
     |---|---|
     | Hàm/lớp khác của pretalx, hàm cùng module | stub |
     | Truy cập CSDL qua ORM/`transaction` | stub, không dùng CSDL thật |
     | `super()` | stub phương thức lớp cha |
     | `self`/`cls` | đối tượng giả |
     | Gọi trên tham số đầu vào | driver truyền đối tượng giả |
     | Thư viện chuẩn, thư viện ngoài, hàm dựng sẵn | giữ nguyên |

   - Unit có lời gọi không xác định được đối tượng sẽ bị loại. Ở lần chạy này không có unit nào rơi vào trường hợp đó.
4. **Lấy mẫu ngẫu nhiên phân tầng theo V(G)**, seed `20261202`.
   - Chỉ tiêu: 200 unit V(G) = 2, 100 unit V(G) 3–4, 100 unit V(G) ≥ 5.
   - Tỷ lệ 50/25/25 giữ như thiết kế mẫu ban đầu, để unit nhiều điểm quyết định có đủ đại diện.
   - Nếu tầng nào ít ứng viên hơn chỉ tiêu thì lấy hết tầng đó, phần thiếu chuyển sang tầng thấp hơn. Lần này không tầng nào thiếu.
5. **Truy vết.** Script được commit trước dữ liệu. Tệp `unitv2_400_summary.json` ghi lại tiêu chí, số lượng sau mỗi bước lọc, kích thước từng tầng và seed.

## Kết quả lọc

| Bước | Còn lại | Bị loại |
|---|---:|---:|
| 0. Hàm/phương thức trong phạm vi | 3.551 | |
| 1. Gọi được từ ngoài (không private) | 3.255 | 296 private |
| 2. Có điểm quyết định trên CFG | 1.405 | 1.788 không có quyết định; 60 bị coverage loại trừ cả hàm; 2 có dòng quyết định bị loại trừ |
| 3. Thực thi độc lập được | 1.405 | 0 |
| 4. Lấy mẫu phân tầng | **400** | |

| Tầng | Ứng viên | Chọn |
|---|---:|---:|
| V(G) = 2 | 706 | 200 |
| V(G) 3–4 | 478 | 100 |
| V(G) ≥ 5 | 221 | 100 |

**Mẫu số**
- 400 trên 3.551 hàm/phương thức trong phạm vi = **11,3%**.
- 400 trên 1.405 ứng viên đạt cả 3 tiêu chí đầu = 28,5%.

**Thành phần mẫu**
- 114 hàm, 286 phương thức.
- 69 unit có truy cập CSDL, cần stub thay cho CSDL thật.
- 98 unit trùng với danh sách 400 unit cũ (`reports/unit_branch_sample_400.csv`).

## Các tệp

| Tệp | Nội dung |
|---|---|
| `unitv2_400.csv` | 400 unit được chọn, xếp theo V(G) giảm dần, mã `V2-001`–`V2-400` |
| `unitv2_candidates.csv` | Toàn bộ 1.405 ứng viên (tập để lấy mẫu) |
| `unitv2_400_summary.json` | Tiêu chí, phễu lọc, tầng, seed, tỷ lệ mẫu |

Các cột của `unitv2_400.csv`:
- `V(G)`: số điểm quyết định + 1.
- `decision_lines`: các dòng có điểm quyết định.
- `driver`: cách gọi unit từ test.
- `stub_count`: số lời gọi cần thay bằng stub.
- `needs_db_stub`: unit có truy cập CSDL hay không.
- `dependencies`: các lời gọi ra ngoài unit, chia theo nhóm.
