# U201 · `event_talk_urls`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/html_export.py`](../../../../src/pretalx/agenda/html_export.py) dòng 83–90 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 7 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 9 − 7 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_angela_html_export_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_angela_html_export_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
83  def event_talk_urls(event):
84      for talk in event.talks:
85          yield talk.urls.public
86          yield talk.urls.ical
87  
88          for resource in talk.public_resources:
89              if resource.resource and resource.resource.url:
90                  yield resource.resource.url
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L84: for talk in event.talks"}
  B2["L85–86: yield talk.urls.public … yield talk.urls.ical"]
  B3{"L88: for resource in talk.public_resources"}
  B4{"L89: if resource.resource and resource.resource.url"}
  B5["L90: yield resource.resource.url"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- lặp --> B2
  B1 -- thoát vòng lặp --> EXIT
  B2 --> B3
  B3 -- thoát vòng lặp --> B1
  B3 -- lặp --> B4
  B4 -- Sai --> B3
  B4 -- Đúng --> B5
  B5 --> B3
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L84→L85 (lặp) | U201-WB-01 |
| 2 | L84→thoát hàm (thoát vòng lặp) | U201-WB-01 |
| 3 | L88→L84 (thoát vòng lặp) | U201-WB-01 |
| 4 | L88→L89 (lặp) | U201-WB-01 |
| 5 | L89→L88 (Sai) | U201-WB-01 |
| 6 | L89→L90 (Đúng) | U201-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U201-WB-01 | Kịch bản dựng trong test: resource branches | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L84→L85 (lặp); L84→thoát hàm (thoát vòng lặp); L88→L84 (thoát vòng lặp); L88→L89 (lặp); L89→L88 (Sai); L89→L90 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U201-WB-01: `Unit/whitebox/test_angela_html_export_units.py::test_event_talk_urls_resource_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
