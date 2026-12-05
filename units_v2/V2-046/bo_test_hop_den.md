# Bộ kiểm thử Hộp đen hợp nhất — V2-046 (`InfoStep.get_resource_formset`)

- **File nguồn:** `src/pretalx/cfp/flow/steps.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_046_InfoStep_get_resource_formset.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self._get_stored_resource_files()` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng file lưu tạm: 0, 1, 2.
  - `self.cfp_session["data"]["info__resources"]` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `stored`: 0 vs 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._resources_enabled`, `submission`, `from_storage`, `self.request.method`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._resources_enabled` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False → trả về None; P2: True → tạo formset | — | Không có biên số – chỉ phân hoạch |
| `submission` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: đối tượng có resources.all(); P2: None → dùng Resource.objects.none() | — | Không có biên số – chỉ phân hoạch |
| `from_storage` | bool | Norm (mặc định hợp lệ) | P1: False; P2: True | — | Không có biên số – chỉ phân hoạch |
| `self.request.method` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: "POST"; P2: khác "POST" (vd "GET") | — | Không có biên số – chỉ phân hoạch |
| `self._get_stored_resource_files()` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng {}; P2: có key mới (chưa có trong FILES); P3: có key trùng FILES (giữ file mới upload) | — | số lượng file lưu tạm: 0, 1, 2 |
| `self.cfp_session["data"]["info__resources"]` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không rỗng; P2: rỗng / không tồn tại | — | số phần tử `stored`: 0 vs 1 |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-046-BB-01` | Phân hoạch | _resources_enabled: P1 | _resources_enabled=False | submission=None, from_storage=False | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-02` | Phân hoạch | _resources_enabled: P2; submission: P1; from_storage: P1; method: P1; stored_files: P2 | POST có FILES={"f1": new1}, stored files {"f2": old2} | submission=sub, from_storage=False | Formset với data=POST, files={"f1": new1, "f2": old2}, queryset=sub.resources.all(), prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-03` | Phân hoạch | method: P1; from_storage: P1; stored_files: P3 | POST có FILES={"f1": new1}, stored files {"f1": old1} | submission=None, from_storage=False | Formset giữ files["f1"] == new1 (không bị ghi đè bởi old1), queryset=Resource.objects.none() | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-04` | Phân hoạch | method: P1; from_storage: P2; stored: P1 | POST nhưng from_storage=True, cfp_session có info__resources={"k": "v"} | submission=sub, from_storage=True | Formset khởi tạo từ QueryDict chứa {"k": "v"}, files=self.get_files(), prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-05` | Phân hoạch | method: P2; stored: P2 | GET, cfp_session={} | submission=None, from_storage=False | Formset khởi tạo không có data/files, chỉ có queryset và prefix="resource" | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-06` | Biên | stored_files có 0 phần tử ({}) | POST, FILES={"a": "v1"}, _get_stored_resource_files() == {} | submission=None, from_storage=False | Formset với files={"a": "v1"} (vòng lặp 0 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-07` | Cận biên | stored_files có 1 phần tử | POST, FILES={}, _get_stored_resource_files() == {"f1": "v1"} | submission=None, from_storage=False | Formset với files={"f1": "v1"} (vòng lặp 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-08` | Cận biên | stored_files có 2 phần tử | POST, FILES={}, _get_stored_resource_files() == {"f1": "v1", "f2": "v2"} | submission=None, from_storage=False | Formset với files={"f1": "v1", "f2": "v2"} (vòng lặp 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-09` | Biên | cfp_session["data"]["info__resources"] có 0 phần tử ({}) | GET, cfp_session={"data": {"info__resources": {}}} | submission=None, from_storage=False | Formset không có data/files | Đúng như kết quả mong đợi | **Pass** |
| `V2-046-BB-10` | Cận biên | cfp_session["data"]["info__resources"] có 1 phần tử | GET, cfp_session={"data": {"info__resources": {"r": "1"}}} | submission=None, from_storage=False | Formset với data chứa "r": "1" | Đúng như kết quả mong đợi | **Pass** |
