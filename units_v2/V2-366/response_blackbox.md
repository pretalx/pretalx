# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-366` (`SpeakerInformationForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/information.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_366_SpeakerInformationForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event | P1: đối tượng event hợp lệ (có submission_types, tracks, has_active_tracks) | P2: event=None → AttributeError |
| Có chủ đề đang hoạt động | P1: True → giữ "limit_tracks" và gán queryset = event.tracks.all(); P2: False → xóa "limit_tracks" khỏi self.fields | — (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-366-BB-01` | Phân hoạch | event: P1; event.has_active_tracks: P1 | super().__init__ được stub khởi tạo instance và fields (limit_types, limit_tracks) | SpeakerInformationForm(event=event_with_tracks) (has_active_tracks=True) | form.instance.event is event; fields["limit_types"].queryset == types_qs; fields["limit_tracks"].queryset == tracks_qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-366-BB-02` | Phân hoạch | event: P1; event.has_active_tracks: P2 | super().__init__ được stub khởi tạo instance và fields (limit_types, limit_tracks) | SpeakerInformationForm(event=event_no_tracks) (has_active_tracks=False) | form.instance.event is event; fields["limit_types"].queryset == types_qs; "limit_tracks" not in form.fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-366-BB-03` | Phân hoạch | event: P2 | super().__init__ được stub khởi tạo instance và fields | SpeakerInformationForm(event=None) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_366_SpeakerInformationForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_366_SpeakerInformationForm___init.py
"""V2-366 (SpeakerInformationForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, event.has_active_tracks
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.person.interfaces.forms.information import SpeakerInformationForm

_PARENT_FORM_CLS = SpeakerInformationForm.__mro__[1]

def _stub_super_init(monkeypatch):
    def fake_init(self, *args, event=None, **kwargs):
        self.instance = SimpleNamespace(event=None)
        self.fields = {
            "limit_types": SimpleNamespace(queryset=None),
            "limit_tracks": SimpleNamespace(queryset=None),
        }

    monkeypatch.setattr(_PARENT_FORM_CLS, "__init__", fake_init)

def test_V2_366_BB_01_active_tracks_sets_both_querysets(monkeypatch):
    _stub_super_init(monkeypatch)
    types_qs = ["talk", "workshop"]
    tracks_qs = ["backend", "frontend"]
    event = SimpleNamespace(
        has_active_tracks=True,
        submission_types=SimpleNamespace(all=MagicMock(return_value=types_qs)),
        tracks=SimpleNamespace(all=MagicMock(return_value=tracks_qs)),
    )

    form = SpeakerInformationForm(event=event)

    assert form.instance.event is event
    assert form.fields["limit_types"].queryset == types_qs
    assert form.fields["limit_tracks"].queryset == tracks_qs

def test_V2_366_BB_02_no_active_tracks_pops_limit_tracks(monkeypatch):
    _stub_super_init(monkeypatch)
    types_qs = ["talk"]
    tracks_mock = MagicMock()
    event = SimpleNamespace(
        has_active_tracks=False,
        submission_types=SimpleNamespace(all=MagicMock(return_value=types_qs)),
        tracks=SimpleNamespace(all=tracks_mock),
    )

    form = SpeakerInformationForm(event=event)

    assert form.instance.event is event
    assert form.fields["limit_types"].queryset == types_qs
    assert "limit_tracks" not in form.fields
    tracks_mock.assert_not_called()

def test_V2_366_BB_03_event_none_raises_attribute_error(monkeypatch):
    _stub_super_init(monkeypatch)

    with pytest.raises(AttributeError):
        SpeakerInformationForm(event=None)
```
