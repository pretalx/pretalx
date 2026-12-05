# U010 · `change_row` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 64–141)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U010_change_row.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.event | P1: có → locale event; P2: None → get_language() | - | không có biên số – chỉ phân hoạch |
| nhãn | P1: question → question.question (không capfirst); P2: change['label'] → capfirst; P3: không có label → tên field capfirst | - | không có biên số – chỉ phân hoạch |
| nhánh hiển thị | P1: có old_display/new_display; P2: BooleanField; P3: choices/ChoiceField; P4: list/tuple; P5: model có get_<field>_display; P6: dict (đa ngôn ngữ); P7: FileField → preformatted; P8: giá trị thường → render_diff markdown | P9: cả old và new là dict rỗng | không có biên số – chỉ phân hoạch |
| số ngôn ngữ (P6) | P1: >=1 | P2: 0 | 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U010-BB-01 | request.event: P1; nhãn: P2; nhánh hiển thị: P1 | request.event=E | field='track', change={'old':1,'new':2,'old_display':'AI','new_display':'Web','label':'track'} | {'rows':[{'label':'Track','old':'AI','new':'Web','question':None}], 'field':'track'} | Đúng như kết quả mong đợi | Pass |
| U010-BB-02 | request.event: P2; nhãn: P3; nhánh hiển thị: P2 | request.event=None | field='is_featured', change={'field':models.BooleanField(),'old':False,'new':True} (không có label) | rows[0]['label']=='Is_featured'; ['old']==BooleanColumn.FALSE_MARK; ['new']==TRUE_MARK; không lỗi khi event None | Đúng như kết quả mong đợi | Pass |
| U010-BB-03 | request.event: P1; nhãn: P1; nhánh hiển thị: P3 | request.event=E; change['question']=Question('t-shirt size') | change={'question':Q,'choices':{'en':'English','de':'German'},'old':['en'],'new':['en','de']} | label=='t-shirt size' (không capfirst); old 'English'; new 'English, German' | Đúng như kết quả mong đợi | Pass |
| U010-BB-04 | request.event: P1; nhãn: P3; nhánh hiển thị: P4 | request.event=E; không choices | field='tags', change={'old':None,'new':['a','b']} | label 'Tags'; old ''; new 'a, b' | Đúng như kết quả mong đợi | Pass |
| U010-BB-05 | request.event: P1; nhãn: P3; nhánh hiển thị: P5 | log.content_object=Submission | field='state', change={'old':'submitted','new':'accepted'} | old/new là nhãn hiển thị của state (get_state_display); content_object không bị thay đổi state sau đó | Đúng như kết quả mong đợi | Pass |
| U010-BB-06 | request.event: P1; nhãn: P3; nhánh hiển thị: P6; số ngôn ngữ (P6): P1 | event.locale='en' | field='title', change={'old':{'en':'Hi'},'new':{'en':'Hello'}} | 1 row language='en', label 'Title' ở row đầu, rowspan=1, diff_data=render_diff('Hi','Hello') | Đúng như kết quả mong đợi | Pass |
| U010-BB-07 | request.event: P1; nhãn: P3; nhánh hiển thị: P7 | request.event=E | field='file', change={'field':models.FileField(),'old':'a.pdf','new':'b.pdf'} | rows[0]['preformatted']==True; diff_data qua preformat_diff (bọc <pre>) | Đúng như kết quả mong đợi | Pass |
| U010-BB-08 | request.event: P2; nhãn: P3; nhánh hiển thị: P8 | request.event=None; change không có 'label'; content_object=Submission | field='abstract', change={'old':'Hello world','new':'Hello there'} | label=='Abstract'; preformatted False; diff_data==render_diff('Hello world','Hello there', markdown=True) (is_diff True) | Đúng như kết quả mong đợi | Pass |
