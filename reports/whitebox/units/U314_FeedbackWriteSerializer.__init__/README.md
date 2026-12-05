# U314 · `FeedbackWriteSerializer.__init__`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/feedback.py`](../../../../src/pretalx/api/serializers/feedback.py) dòng 26–30 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U314_FeedbackWriteSerializer___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U314_FeedbackWriteSerializer___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
26      def __init__(self, *args, **kwargs):
27          super().__init__(*args, **kwargs)
28          if self.event:
29              self.fields["submission"].queryset = self.event.talks
30              self.fields["speaker"].queryset = self.event.speakers
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L27–28: if self.event"}
  B2["L29–30: self.fields[#quot;submission#… … self.fields[#quot;speaker#quo…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L28→L29 (Đúng) | U314-WB-01 |
| 2 | L28→thoát hàm (Sai) | U314-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U314-WB-01 | Kịch bản dựng trong test: feedback write serializer init with event sets querysets | assert serializer.fields["submission"].queryset is talks_qs; assert serializer.fields["speaker"].queryset is speakers_qs | L28→L29 (Đúng) | Pass |
| U314-WB-02 | Kịch bản dựng trong test: feedback write serializer init without event keeps empty querysets | assert list(serializer.fields["submission"].queryset) == []; assert list(serializer.fields["speaker"].queryset) == [] | L28→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U314-WB-01: `Unit/bo_test_c2/test_U314_FeedbackWriteSerializer___init.py::test_feedback_write_serializer_init_with_event_sets_querysets`
- U314-WB-02: `Unit/bo_test_c2/test_U314_FeedbackWriteSerializer___init.py::test_feedback_write_serializer_init_without_event_keeps_empty_querysets`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
