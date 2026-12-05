# U319 · `SpeakerViewSet.can_change_submissions`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/speaker.py`](../../../../src/pretalx/api/views/speaker.py) dòng 95–98 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U319_SpeakerViewSet_can_change_submissions.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U319_SpeakerViewSet_can_change_submissions.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
94      @cached_property
95      def can_change_submissions(self):
96          return self.event and self.request.user.has_perm(
97              "submission.orga_update_submission", self.event
98          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L96: return self.event and self.request.user.has_perm("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.event` (L96) | toán hạng and | Đúng: U319-WB-02 | Sai: U319-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U319-WB-01 | has_event=False; perm_result=True | expected=None ¦ assert view.can_change_submissions == expected | self.event = Sai | Pass |
| U319-WB-02 | has_event=True; perm_result=False | expected=False ¦ assert view.can_change_submissions == expected | self.event = Đúng | Pass |

Test tương ứng (pytest node id):

- U319-WB-01: `Unit/bo_test_c2/test_U319_SpeakerViewSet_can_change_submissions.py::test_speaker_can_change_submissions[False-True-None]`
- U319-WB-02: `Unit/bo_test_c2/test_U319_SpeakerViewSet_can_change_submissions.py::test_speaker_can_change_submissions[True-False-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
