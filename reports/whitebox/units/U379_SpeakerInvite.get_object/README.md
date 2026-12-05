# U379 · `SpeakerInvite.get_object`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/speaker.py`](../../../../src/pretalx/orga/views/speaker.py) dòng 276–280 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U379_SpeakerInvite_get_object.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U379_SpeakerInvite_get_object.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
276      def get_object(self):
277          speaker = super().get_object()
278          if speaker.user_id:
279              raise Http404
280          return speaker
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L277–278: if speaker.user_id"}
  B2["L279: raise Http404"]
  B3["L280: return speaker"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L278→L279 (Đúng) | U379-WB-01 |
| 2 | L278→L280 (Sai) | U379-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U379-WB-01 | Kịch bản dựng trong test: speaker invite get object raises 404 when user exists | ném Http404 | L278→L279 (Đúng) | Pass |
| U379-WB-02 | Kịch bản dựng trong test: speaker invite get object returns speaker without user | assert view.get_object() is speaker_obj | L278→L280 (Sai) | Pass |

Test tương ứng (pytest node id):

- U379-WB-01: `Unit/bo_test_c2/test_U379_SpeakerInvite_get_object.py::test_speaker_invite_get_object_raises_404_when_user_exists`
- U379-WB-02: `Unit/bo_test_c2/test_U379_SpeakerInvite_get_object.py::test_speaker_invite_get_object_returns_speaker_without_user`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
