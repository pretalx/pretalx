# U364 · `SpeakerInformationTable.__init__`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/speaker.py`](../../../../src/pretalx/orga/tables/speaker.py) dòng 63–67 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U364_SpeakerInformationTable___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U364_SpeakerInformationTable___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
63      def __init__(self, *args, **kwargs):
64          super().__init__(*args, **kwargs)
65          self.exclude = list(self.exclude)
66          if not self.event.has_active_tracks:
67              self.exclude.append("limit_tracks")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L64–66: if not self.event.has_active_tracks"}
  B2["L67: self.exclude.append(#quot;limit_tracks#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L66→L67 (Đúng) | U364-WB-01 |
| 2 | L66→thoát hàm (Sai) | U364-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U364-WB-01 | has_active_tracks=False | expected_excluded=['limit_tracks'] ¦ assert table.exclude == expected_excluded | L66→L67 (Đúng) | Pass |
| U364-WB-02 | has_active_tracks=True | expected_excluded=[] ¦ assert table.exclude == expected_excluded | L66→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U364-WB-01: `Unit/bo_test_c2/test_U364_SpeakerInformationTable___init.py::test_speaker_information_table_init_limit_tracks_exclude[False-expected_excluded1]`
- U364-WB-02: `Unit/bo_test_c2/test_U364_SpeakerInformationTable___init.py::test_speaker_information_table_init_limit_tracks_exclude[True-expected_excluded0]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
