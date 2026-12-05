# U148 · `SpeakerView.get_context_data`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/agenda/views/speaker.py`](../../../../src/pretalx/agenda/views/speaker.py) dòng 72–98 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U148_SpeakerView_get_context_data.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U148_SpeakerView_get_context_data.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
72      def get_context_data(self, **kwargs):
73          context = super().get_context_data(**kwargs)
74          answers = public_answers_for_speaker(self.speaker)
75          short_answers = []
76          long_answers = []
77          icon_answers = []
78          for answer in answers:
79              if answer.question.variant in QuestionVariant.short_answers:
80                  if answer.question.show_icon:
81                      icon_answers.append(answer)
82                  else:
83                      short_answers.append(answer)
84              else:
85                  long_answers.append(answer)
86          context["short_answers"] = short_answers
87          context["long_answers"] = long_answers
88          context["icon_answers"] = icon_answers
89          context["show_avatar"] = (
90              self.speaker.avatar_url and self.request.event.cfp.request_avatar
91          )
92          context["show_sidebar"] = (
93              context["show_avatar"] or len(short_answers) or len(icon_answers)
94          )
95          context["signed_up_codes"] = signed_up_submission_codes(
96              self.request.event, self.request.user
97          )
98          return context
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L73–77: context = super().get_context… … icon_answers = []"]
  B2{"L78: for answer in answers"}
  B3{"L79: if answer.question.variant in QuestionVariant.short_answers"}
  B4{"L80: if answer.question.show_icon"}
  B5["L81: icon_answers.append(answer)"]
  B6["L83: short_answers.append(answer)"]
  B7["L85: long_answers.append(answer)"]
  B8["L86–98: context[#quot;short_answers#q… … return context"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B8
  B3 -- Đúng --> B4
  B3 -- Sai --> B7
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B2
  B6 --> B2
  B7 --> B2
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L78→L79 (lặp) | U148-WB-01 |
| 2 | L78→L86 (thoát vòng lặp) | U148-WB-01 |
| 3 | L79→L80 (Đúng) | U148-WB-01 |
| 4 | L79→L85 (Sai) | U148-WB-01 |
| 5 | L80→L81 (Đúng) | U148-WB-01 |
| 6 | L80→L83 (Sai) | U148-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U148-WB-01 | Kịch bản dựng trong test: speaker view get context data classifies answers and sets avatar | assert ctx["base"] is True; assert ctx["extra"] == "val"; assert ctx["icon_answers"] == [icon_answer]; … (+5 assert) | L78→L79 (lặp); L78→L86 (thoát vòng lặp); L79→L80 (Đúng); L79→L85 (Sai); L80→L81 (Đúng); L80→L83 (Sai) | Pass |

Test tương ứng (pytest node id):

- U148-WB-01: `Unit/bo_test_c2/test_U148_SpeakerView_get_context_data.py::test_speaker_view_get_context_data_classifies_answers_and_sets_avatar`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
