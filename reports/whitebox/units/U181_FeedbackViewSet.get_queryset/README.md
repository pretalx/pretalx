# U181 · `FeedbackViewSet.get_queryset`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/feedback.py`](../../../../src/pretalx/api/views/feedback.py) dòng 72–91 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 3 |
| File test | [`test_U181_FeedbackViewSet_get_queryset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U181_FeedbackViewSet_get_queryset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
72      def get_queryset(self):
73          if self.request.user.is_anonymous:
74              return Feedback.objects.none()
75  
76          queryset = Feedback.objects.filter(talk__event=self.event).select_related(
77              "talk", "talk__event", "speaker"
78          )
79          if self.check_expanded_fields("submission"):
80              queryset = queryset.select_related("talk__submission_type", "talk__track")
81          if self.check_expanded_fields("speaker"):
82              queryset = queryset.select_related(
83                  "speaker__user", "speaker__profile_picture"
84              )
85          if fields := self.check_expanded_fields(
86              "submission.track", "submission.submission_type"
87          ):
88              queryset = queryset.select_related(
89                  *[field.replace("submission.", "talk__", 1) for field in fields]
90              )
91          return queryset
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L73: if self.request.user.is_anonymous"}
  B2["L74: return Feedback.objects.none()"]
  B3{"L76–79: if self.check_expanded_fields('submission')"}
  B4["L80: queryset = queryset.select_related(#quot;talk__submission_type#quot;,…"]
  B5{"L81: if self.check_expanded_fields('speaker')"}
  B6["L82: queryset = queryset.select_related("]
  B7{"L85: if (fields := self.check_expanded_fields('submission.track'…"}
  B8["L88: queryset = queryset.select_related("]
  B9["L91: return queryset"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L73→L74 (Đúng) | U181-WB-03 |
| 2 | L73→L76 (Sai) | U181-WB-02, U181-WB-01 |
| 3 | L79→L80 (Đúng) | U181-WB-01 |
| 4 | L79→L81 (Sai) | U181-WB-02 |
| 5 | L81→L82 (Đúng) | U181-WB-01 |
| 6 | L81→L85 (Sai) | U181-WB-02 |
| 7 | L85→L88 (Đúng) | U181-WB-01 |
| 8 | L85→L91 (Sai) | U181-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U181-WB-01 | Kịch bản dựng trong test: feedback get queryset with all expands | assert result is query; assert query.select_related_calls == [ ("talk", "talk__event", "speaker"), ("talk__submission_type", "talk__track"), ("speaker__user", "speaker__profile_picture"), ("talk__track", "talk__submission_type"), ] | L73→L76 (Sai); L79→L80 (Đúng); L81→L82 (Đúng); L85→L88 (Đúng) | Pass |
| U181-WB-02 | Kịch bản dựng trong test: feedback get queryset without expands | assert result is query; assert query.filter_kwargs == {"talk__event": view.event}; assert query.select_related_calls == [("talk", "talk__event", "speaker")] | L73→L76 (Sai); L79→L81 (Sai); L81→L85 (Sai); L85→L91 (Sai) | Pass |
| U181-WB-03 | Kịch bản dựng trong test: feedback get queryset returns none for anonymous user | assert result is query; assert query.none_called is True; assert query.filter_kwargs is None | L73→L74 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U181-WB-01: `Unit/bo_test_c2/test_U181_FeedbackViewSet_get_queryset.py::test_feedback_get_queryset_with_all_expands`
- U181-WB-02: `Unit/bo_test_c2/test_U181_FeedbackViewSet_get_queryset.py::test_feedback_get_queryset_without_expands`
- U181-WB-03: `Unit/bo_test_c2/test_U181_FeedbackViewSet_get_queryset.py::test_feedback_get_queryset_returns_none_for_anonymous_user`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
