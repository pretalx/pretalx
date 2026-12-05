# U073 · `LogMixin.get_instance_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 128–169)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U073_LogMixin_get_instance_data.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| tên field | P1: field thường được ghi | P2: thuộc excluded (created, updated, is_active, last_login, user, event, code); P3: tên ∈ SENSITIVE_KEYS; P4: chứa 'thumbnail'; P5: auto_now/auto_now_add → bỏ | không có biên số – chỉ phân hoạch |
| loại field | P1: ForeignKey → giá trị *_id; P2: FileField có/không file; P3: UUIDField có/None; P4: LazyI18nString; P5: kiểu khác → json_roundtrip | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U073-BB-01 | tên field: P1; loại field: P1 | Submission track_id=3 | sub.get_instance_data() | data['track']==3 (giá trị attname, không truy vấn Track) | Đúng như kết quả mong đợi | Pass |
| U073-BB-02 | tên field: P1; loại field: P2 (có file) | Event logo='event/logo.webp' | event.get_instance_data() | data['logo']=='event/logo.webp' | Đúng như kết quả mong đợi | Pass |
| U073-BB-03 | tên field: P1; loại field: P2 (rỗng) | Event không có logo | event.get_instance_data() | data['logo'] is None | Đúng như kết quả mong đợi | Pass |
| U073-BB-04 | tên field: P1; loại field: P3 | model có UUIDField giá trị UUID('12345678-1234-5678-1234-567812345678') / None | obj.get_instance_data() | Giá trị '12345678-1234-5678-1234-567812345678' / None | Đúng như kết quả mong đợi | Pass |
| U073-BB-05 | tên field: P1; loại field: P4 | Question.question=LazyI18nString({'en':'Size','de':''}) | question.get_instance_data() | data['question']=={'en':'Size'} (bỏ ngôn ngữ rỗng) | Đúng như kết quả mong đợi | Pass |
| U073-BB-06 | tên field: P1; loại field: P5 | Submission duration=30, state='submitted' | sub.get_instance_data() | data['duration']==30; data['state']=='submitted' | Đúng như kết quả mong đợi | Pass |
| U073-BB-07 | tên field: P2 | Submission đã lưu (code='ABC', event=E) | sub.get_instance_data() | Kết quả không chứa các khóa 'created','updated','event','code' | Đúng như kết quả mong đợi | Pass |
| U073-BB-08 | tên field: P3 | User có field 'password' | user.get_instance_data() | Không chứa khóa 'password' | Đúng như kết quả mong đợi | Pass |
| U073-BB-09 | tên field: P4 | ProfilePicture có avatar_thumbnail, avatar_thumbnail_tiny | pic.get_instance_data() | Không chứa khóa chứa 'thumbnail' | Đúng như kết quả mong đợi | Pass |
| U073-BB-10 | tên field: P5 | model LogMixin có field 'timestamp' = DateTimeField(auto_now_add=True) và 'modified' = DateTimeField(auto_now=True) | obj.get_instance_data() | Không chứa khóa 'timestamp' và 'modified' | Đúng như kết quả mong đợi | Pass |
