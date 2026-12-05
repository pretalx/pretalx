# U320 · `SpeakerViewSet.get_serializer_context`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/speaker.py`](../../../../src/pretalx/api/views/speaker.py) dòng 117–130 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U320_SpeakerViewSet_get_serializer_context.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U320_SpeakerViewSet_get_serializer_context.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
117      def get_serializer_context(self):
118          context = super().get_serializer_context()
119          if not self.event:
120              return context
121          context["questions"] = questions_for_user(self.event, self.request.user)
122          # We don’t need to check for anonymisation here, because endpoint access implies
123          # that the user isn’t restricted to anonymised content.
124          context["submissions"] = self.submissions_for_user
125          is_public = not self.request.user.has_perm(
126              "submission.orga_list_submission", self.event
127          )
128          context["public_tags"] = is_public
129          context["public_resources"] = is_public
130          return context
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L118–119: if not self.event"}
  B2["L120: return context"]
  B3["L121–130: context[#quot;questions#quot;… … return context"]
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
| 1 | L119→L120 (Đúng) | U320-WB-02 |
| 2 | L119→L121 (Sai) | U320-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U320-WB-01 | is_orga=False | assert result == { "base": True, "questions": ["q1"], "submissions": ["sub1"], "public_tags": not is_orga, "public_resources": not is_orga, } | L119→L121 (Sai) | Pass |
| U320-WB-02 | Kịch bản dựng trong test: speaker get serializer context without event | assert view.get_serializer_context() == {"base": True} | L119→L120 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U320-WB-01: `Unit/bo_test_c2/test_U320_SpeakerViewSet_get_serializer_context.py::test_speaker_get_serializer_context_with_event[False]`
- U320-WB-02: `Unit/bo_test_c2/test_U320_SpeakerViewSet_get_serializer_context.py::test_speaker_get_serializer_context_without_event`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
