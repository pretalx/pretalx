# Kiểm thử Hộp đen hợp nhất — V2-196 (`SubmissionInfoForm.save`)

- **File nguồn:** `src/pretalx/submission/interfaces/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_196_SubmissionInfoForm_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số cặp giá trị mặc định (self.default_values) | Số lượng phần tử (bước nhảy 1) | 3 cặp | 0 (không thể < 0, vòng lặp 0 lần), 1 (vòng lặp 1 lần), 2 (vòng lặp 2 lần) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cờ lưu cơ sở dữ liệu (commit), Dữ liệu đã làm sạch (self.cleaned_data), Tham số bổ sung (**kwargs).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Cờ lưu cơ sở dữ liệu (commit) | P1: True (lưu xuống cơ sở dữ liệu); P2: False (chưa lưu xuống cơ sở dữ liệu) | — |
| Số cặp giá trị mặc định (self.default_values) | P1: Từ điển rỗng (0 cặp); P2: Từ điển có từ 1 cặp giá trị trở lên | — |
| Dữ liệu đã làm sạch (self.cleaned_data) | P1: Có chứa khóa "image"; P2: Không chứa khóa "image" | — |
| Tham số bổ sung (**kwargs) | P1: Không có hoặc có các tham số phụ truyền tiếp cho lớp cha | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-196-BB-01` | Phân hoạch | commit: P1; default_values: P2; cleaned_data: P1 | stub super().save, self.default_values={"title": "Talk"}, self.cleaned_data={"image": "img.png"} | form.save(commit=True) | Gán instance.title = "Talk", gọi super().save(commit=True), gọi instance.process_image("image"), trả về kết quả từ super().save | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-02` | Phân hoạch | commit: P1; default_values: P1; cleaned_data: P2 | stub super().save, self.default_values={}, self.cleaned_data={"title": "X"} | form.save(commit=True) | Không gán thêm thuộc tính nào, gọi super().save(commit=True), không gọi process_image, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-03` | Phân hoạch | commit: P2; default_values: P2; cleaned_data: P1 | stub super().save, self.default_values={"duration": 30}, self.cleaned_data={"image": "img.png"} | form.save(commit=False) | Gán instance.duration = 30, gọi super().save(commit=False), KHÔNG gọi process_image, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-04` | Phân hoạch | commit: P2; default_values: P1; cleaned_data: P2 | stub super().save, self.default_values={}, self.cleaned_data={} | form.save(commit=False, extra="k") | Truyền commit=False, extra="k" cho super().save, không gọi process_image, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-05` | Biên | len(self.default_values) == 0 (vòng lặp 0 lần) | stub super().save, self.default_values={}, self.cleaned_data={} | form.save() | Không gán thuộc tính nào lên instance, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-06` | Cận biên | len(self.default_values) == 1 (vòng lặp 1 lần) | stub super().save, self.default_values={"a": 1}, self.cleaned_data={} | form.save() | Gán instance.a = 1, trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-196-BB-07` | Cận biên | len(self.default_values) == 2 (vòng lặp 2 lần) | stub super().save, self.default_values={"a": 1, "b": 2}, self.cleaned_data={} | form.save() | Gán cả instance.a = 1 và instance.b = 2, trả về result | Đúng như kết quả mong đợi | **Pass** |
