# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-293` (`BaseEventExtraLinkFormSet.save_new`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/event/interfaces/forms/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_293_BaseEventExtraLinkFormSet_save_new.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Commit | P1: True; P2: False | — |
| Self.role | P1: role hợp lệ của formset (vd 'footer'/'header') | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-293-BB-01` | Phân hoạch | commit: P1; self.role: P1 | formset role='footer', form hợp lệ (label='Imprint', url='https://x.org') | save_new(form, commit=True) | Trả về instance có role='footer', pk khác None (đã lưu DB) | Đúng như kết quả mong đợi | **Pass** |
| `V2-293-BB-02` | Phân hoạch | commit: P2; self.role: P1 | như trên | save_new(form, commit=False) | Trả về instance có role='footer', pk is None; DB không thêm bản ghi | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_293_BaseEventExtraLinkFormSet_save_new.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_293_BaseEventExtraLinkFormSet_save_new.py
"""V2-293 (BaseEventExtraLinkFormSet.save_new) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): commit, self.role
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.forms.models import BaseInlineFormSet

from pretalx.event.interfaces.forms.event import BaseEventFooterLinkFormSet


@pytest.mark.parametrize("commit", [True, False], ids=["V2-293-BB-01", "V2-293-BB-02"])
def test_extra_link_save_new(monkeypatch, commit):
    saved_instances = []

    def fake_save_new(self, form, commit=True):
        inst = SimpleNamespace(pk=None, role=None)

        def fake_save():
            inst.pk = 1
            saved_instances.append(inst)

        inst.save = fake_save
        return inst

    monkeypatch.setattr(BaseInlineFormSet, "save_new", fake_save_new)
    formset = BaseEventFooterLinkFormSet.__new__(BaseEventFooterLinkFormSet)
    form = SimpleNamespace(cleaned_data={"label": "Imprint", "url": "https://x.org"})

    instance = formset.save_new(form, commit=commit)
    assert instance.role == "footer"
    if commit:
        assert instance.pk is not None
        assert saved_instances == [instance]
    else:
        assert instance.pk is None
        assert saved_instances == []
```
