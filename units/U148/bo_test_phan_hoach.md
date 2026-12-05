# U148 · `SpeakerView.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/speaker.py` (dòng 72–98)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U148_SpeakerView_get_context_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| answer.question.variant | P1: thuộc short_answers (number,string,url,date,...); P2: khác (text, choices...) | - | không có biên số – chỉ phân hoạch |
| question.show_icon (với short) | P1: True → icon_answers; P2: False → short_answers | - | không có biên số – chỉ phân hoạch |
| speaker.avatar_url | P1: có; P2: None | - | không có biên số – chỉ phân hoạch |
| cfp.request_avatar | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| số câu trả lời public | P1: 0; P2: >=1 | - | 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U148-BB-01 | answer.question.variant: P1; question.show_icon (với short): P2; speaker.avatar_url: P1; cfp.request_avatar: P1; số câu trả lời public: P2 | speaker có ảnh, cfp.request_avatar=True; 1 answer public, question variant='string', show_icon=False | GET trang speaker | short_answers=[answer]; icon_answers=[]; long_answers=[]; show_avatar truthy (= avatar_url and cfp.request_avatar, tức True); show_sidebar truthy | Đúng như kết quả mong đợi | Pass |
| U148-BB-02 | answer.question.variant: P1; question.show_icon (với short): P1; speaker.avatar_url: P2; cfp.request_avatar: P2; số câu trả lời public: P2 | speaker không ảnh, request_avatar=False; 1 answer variant='url', show_icon=True | GET trang speaker | icon_answers=[answer]; short_answers=[]; long_answers=[]; show_avatar falsy; show_sidebar truthy (len(icon_answers)=1) | Đúng như kết quả mong đợi | Pass |
| U148-BB-03 | answer.question.variant: P2; speaker.avatar_url: P2; cfp.request_avatar: P1; số câu trả lời public: P2 | speaker không ảnh, request_avatar=True; 1 answer variant='text' | GET trang speaker | long_answers=[answer]; short/icon_answers=[]; show_avatar falsy (None); show_sidebar falsy (0) | Đúng như kết quả mong đợi | Pass |
| U148-BB-04 | speaker.avatar_url: P1; cfp.request_avatar: P2; số câu trả lời public: P1 | speaker có ảnh, request_avatar=False; không có câu trả lời public | GET trang speaker | short/long/icon_answers = []; show_avatar False; show_sidebar falsy (0) | Đúng như kết quả mong đợi | Pass |
