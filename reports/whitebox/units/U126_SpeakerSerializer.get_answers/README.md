# U126 · `SpeakerSerializer.get_answers`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/speaker.py`](../../../../src/pretalx/api/serializers/speaker.py) dòng 67–79 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U126_SpeakerSerializer_get_answers.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U126_SpeakerSerializer_get_answers.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
66      @extend_schema_field(list[int])
67      def get_answers(self, obj):
68          questions = self.context.get("questions", [])
69          if not questions:
70              return []
71          question_pks = {q.pk for q in questions if q.target == QuestionTarget.SPEAKER}
72          # Use prefetched answers, filter in Python
73          answers = sorted(
74              [a for a in obj.answers.all() if a.question_id in question_pks],
75              key=lambda a: a.question.position,
76          )
77          if serializer := self.get_extra_flex_field("answers"):
78              return serializer.to_representation(answers)
79          return [a.pk for a in answers]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L68–69: if not questions"}
  B2["L70: return []"]
  B3{"L71–77: if (serializer := self.get_extra_flex_field('answers'))"}
  B4["L78: return serializer.to_representation(answers)"]
  B5["L79: return [a.pk for a in answers]"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L69→L70 (Đúng) | U126-WB-02 |
| 2 | L69→L71 (Sai) | U126-WB-03, U126-WB-01 |
| 3 | L77→L78 (Đúng) | U126-WB-03 |
| 4 | L77→L79 (Sai) | U126-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U126-WB-01 | Kịch bản dựng trong test: speaker serializer get answers filters sorts and returns pks | assert serializer.get_answers(_speaker_obj(answers)) == [101, 102] | L69→L71 (Sai); L77→L79 (Sai) | Pass |
| U126-WB-02 | Kịch bản dựng trong test: speaker serializer get answers returns empty without questions | assert serializer.get_answers(_speaker_obj([])) == [] | L69→L70 (Đúng) | Pass |
| U126-WB-03 | Kịch bản dựng trong test: speaker serializer get answers uses expanded serializer | assert serializer.get_answers(_speaker_obj([answer])) == [{"id": 101}] | L69→L71 (Sai); L77→L78 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U126-WB-01: `Unit/bo_test_c2/test_U126_SpeakerSerializer_get_answers.py::test_speaker_serializer_get_answers_filters_sorts_and_returns_pks`
- U126-WB-02: `Unit/bo_test_c2/test_U126_SpeakerSerializer_get_answers.py::test_speaker_serializer_get_answers_returns_empty_without_questions`
- U126-WB-03: `Unit/bo_test_c2/test_U126_SpeakerSerializer_get_answers.py::test_speaker_serializer_get_answers_uses_expanded_serializer`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
