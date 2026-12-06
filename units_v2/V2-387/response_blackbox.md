# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-387` (`Answer.save`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/models/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_387_Answer_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Update_fields | P1: None; P2: iterable không chứa "answer_file" (vd. ["answer"], []); P3: iterable chứa "answer_file" (vd. ["answer_file"], ("answer_file", "question")) | — |
| Self.answer_file.name | P1: chuỗi tên tệp hợp lệ (vd. "uploads/slides.pdf") | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-387-BB-01` | Phân hoạch | update_fields: P1 | self.answer="old", super().save được stub | save(update_fields=None) | self.answer giữ nguyên "old", gọi super().save(update_fields=None) và trả về kết quả của super().save | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-02` | Phân hoạch | update_fields: P2 | self.answer="old", super().save được stub | save(update_fields=["question"]) | self.answer giữ nguyên "old", gọi super().save(update_fields=["question"]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-03` | Phân hoạch | update_fields: P3; self.answer_file.name: P1 | self.answer="old", self.answer_file.name="uploads/slides.pdf", super().save được stub | save(update_fields=["answer_file"]) | self.answer == "file://uploads/slides.pdf", gọi super().save(update_fields={"answer_file", "answer"}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-04` | Phân hoạch | update_fields: P3 (nhiều trường); self.answer_file.name: P1 | self.answer_file.name="a.txt", super().save được stub | save("arg1", update_fields=("answer_file", "question"), force_update=True) | self.answer == "file://a.txt", gọi super().save("arg1", update_fields={"answer_file", "question", "answer"}, force_update=True) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_387_Answer_save.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_387_Answer_save.py
"""V2-387 (Answer.save) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): update_fields, self.answer_file.name
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from unittest.mock import MagicMock

from pretalx.common.models.mixins import PretalxModel

from pretalx.submission.models.question import Answer

def _make_answer(answer="old", file_name="uploads/slides.pdf"):
    return Answer(answer=answer, answer_file=file_name)

def test_V2_387_BB_01_update_fields_none(monkeypatch):
    super_save = MagicMock(return_value="saved")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="old")

    result = obj.save(update_fields=None)

    assert result == "saved"
    assert obj.answer == "old"
    super_save.assert_called_once_with(update_fields=None)

def test_V2_387_BB_02_update_fields_without_answer_file(monkeypatch):
    super_save = MagicMock(return_value="saved")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="old")

    result = obj.save(update_fields=["question"])

    assert result == "saved"
    assert obj.answer == "old"
    super_save.assert_called_once_with(update_fields=["question"])

def test_V2_387_BB_03_update_fields_with_answer_file(monkeypatch):
    super_save = MagicMock(return_value="saved")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="old", file_name="uploads/slides.pdf")

    result = obj.save(update_fields=["answer_file"])

    assert result == "saved"
    assert obj.answer == "file://uploads/slides.pdf"
    super_save.assert_called_once_with(update_fields={"answer_file", "answer"})

def test_V2_387_BB_04_update_fields_with_answer_file_and_extra_args(monkeypatch):
    super_save = MagicMock(return_value="saved")
    monkeypatch.setattr(PretalxModel, "save", super_save)
    obj = _make_answer(answer="old", file_name="a.txt")

    result = obj.save(
        "arg1", update_fields=("answer_file", "question"), force_update=True
    )

    assert result == "saved"
    assert obj.answer == "file://a.txt"
    super_save.assert_called_once_with(
        "arg1",
        update_fields={"answer_file", "question", "answer"},
        force_update=True,
    )
```
