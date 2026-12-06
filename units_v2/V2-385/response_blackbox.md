# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-385` (`SubmissionInfoForm.clean_tags`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/interfaces/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_385_SubmissionInfoForm_clean_tags.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.cleaned_data.get("tags") | P1: thiếu khóa / None / rỗng []; P2: có >= 1 tag | — |
| Self.instance._state.adding | P1: True (bản ghi mới); P2: False (bản ghi đã lưu) | — |
| Self.instance.tags.filter(is_public=False) | P1: rỗng []; P2: có >= 1 tag nội bộ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-385-BB-01` | Phân hoạch | cleaned_data: P1; adding: P1 | cleaned_data = {}, adding = True | SubmissionInfoForm.clean_tags(form) | set(), không gọi instance.tags.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-02` | Phân hoạch | cleaned_data: P2; adding: P1 | cleaned_data = {"tags": ["pub1"]}, adding = True | SubmissionInfoForm.clean_tags(form) | {"pub1"}, không gọi instance.tags.filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-03` | Phân hoạch | cleaned_data: P1; adding: P2; private tags: P2 | cleaned_data = {"tags": None}, adding = False, filter(is_public=False) trả ["priv1"] | SubmissionInfoForm.clean_tags(form) | {"priv1"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-04` | Phân hoạch | cleaned_data: P2; adding: P2; private tags: P1 | cleaned_data = {"tags": ["pub1"]}, adding = False, filter(is_public=False) trả [] | SubmissionInfoForm.clean_tags(form) | {"pub1"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-385-BB-05` | Phân hoạch | cleaned_data: P2; adding: P2; private tags: P2 | cleaned_data = {"tags": ["pub1", "shared"]}, adding = False, filter(is_public=False) trả ["priv1", "shared"] | SubmissionInfoForm.clean_tags(form) | {"pub1", "priv1", "shared"} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_385_SubmissionInfoForm_clean_tags.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_385_SubmissionInfoForm_clean_tags.py
"""V2-385 (SubmissionInfoForm.clean_tags) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.cleaned_data.get("tags"), self.instance._state.adding, self.instance.tags.filter(is_public=False)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm

def _make_form(cleaned_data, adding, private_tags=()):
    filter_mock = MagicMock(return_value=private_tags)
    form = SimpleNamespace(
        cleaned_data=cleaned_data,
        instance=SimpleNamespace(
            _state=SimpleNamespace(adding=adding),
            tags=SimpleNamespace(filter=filter_mock),
        ),
    )
    return form, filter_mock

def test_V2_385_BB_01_missing_tags_adding_true():
    form, filter_mock = _make_form(cleaned_data={}, adding=True)
    assert SubmissionInfoForm.clean_tags(form) == set()
    filter_mock.assert_not_called()

def test_V2_385_BB_02_public_tags_adding_true():
    form, filter_mock = _make_form(cleaned_data={"tags": ["pub1"]}, adding=True)
    assert SubmissionInfoForm.clean_tags(form) == {"pub1"}
    filter_mock.assert_not_called()

def test_V2_385_BB_03_none_tags_adding_false_merges_private():
    form, filter_mock = _make_form(
        cleaned_data={"tags": None}, adding=False, private_tags=["priv1"]
    )
    assert SubmissionInfoForm.clean_tags(form) == {"priv1"}
    filter_mock.assert_called_once_with(is_public=False)

def test_V2_385_BB_04_public_tags_adding_false_no_private():
    form, filter_mock = _make_form(
        cleaned_data={"tags": ["pub1"]}, adding=False, private_tags=[]
    )
    assert SubmissionInfoForm.clean_tags(form) == {"pub1"}
    filter_mock.assert_called_once_with(is_public=False)

def test_V2_385_BB_05_public_and_private_tags_merged_without_duplicates():
    form, filter_mock = _make_form(
        cleaned_data={"tags": ["pub1", "shared"]},
        adding=False,
        private_tags=["priv1", "shared"],
    )
    assert SubmissionInfoForm.clean_tags(form) == {"pub1", "priv1", "shared"}
    filter_mock.assert_called_once_with(is_public=False)
```
