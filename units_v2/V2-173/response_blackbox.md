# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-173` (`AddSpeakerForm.add_speaker_to`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_173_AddSpeakerForm_add_speaker_to.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.has_speaker_data | P1: False → trả về None; P2: True → giải quyết và thêm diễn giả | không có |
| Speaker.user_id (từ self._resolve_speaker(user)) | P1: có user_id (truthy) → gọi notify_speaker_added; P2: user_id là None → gọi self._send_invite_if_requested | không có |
| Self.cleaned_data.get('locale') | P1: chuỗi không rỗng (vd. 'de') → truyền locale='de'; P2: rỗng ('') hoặc không có → truyền locale=None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-173-BB-01` | Phân hoạch | has_speaker_data: P1 | self.has_speaker_data = False | add_speaker_to(submission, user=u) | Trả về None, không gọi add_speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-02` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P1; locale: P1 | speaker = Speaker(user_id=10), cleaned_data={'locale': 'de'} | add_speaker_to(submission, user=u) | Gọi add_speaker(submission, speaker, log_user=u) và notify_speaker_added(submission, speaker, locale='de'), không gọi _send_invite_if_requested, trả về speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-03` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P1; locale: P2 | speaker = Speaker(user_id=11), cleaned_data={'locale': ''} | add_speaker_to(submission) | Gọi add_speaker(submission, speaker, log_user=None) và notify_speaker_added(submission, speaker, locale=None), trả về speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-173-BB-04` | Phân hoạch | has_speaker_data: P2; speaker.user_id: P2 | speaker = Speaker(user_id=None) | add_speaker_to(submission, user=u) | Gọi add_speaker(submission, speaker, log_user=u) và _send_invite_if_requested(speaker, submission=submission, user=u), không gọi notify_speaker_added, trả về speaker | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_173_AddSpeakerForm_add_speaker_to.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_173_AddSpeakerForm_add_speaker_to.py
"""V2-173 (AddSpeakerForm.add_speaker_to) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.has_speaker_data, speaker.user_id (từ self._resolve_speaker(user)), self.cleaned_data.get('locale')
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from pretalx.orga.forms import submission as sub_forms

from pretalx.orga.forms.submission import AddSpeakerForm

pytestmark = pytest.mark.unit

def _make_form(*, has_data=True, speaker=None, cleaned_data=None):
    invites = []
    form = SimpleNamespace(
        has_speaker_data=has_data,
        cleaned_data=cleaned_data if cleaned_data is not None else {},
        _resolve_speaker=lambda user: speaker,
        _send_invite_if_requested=lambda spk, **kw: invites.append((spk, kw)),
        invites=invites,
    )
    return form

def test_V2_173_BB_01(monkeypatch):
    added = []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: added.append((a, kw)))
    form = _make_form(has_data=False)
    assert AddSpeakerForm.add_speaker_to(form, SimpleNamespace(pk=1), user=SimpleNamespace(pk=2)) is None
    assert added == []

def test_V2_173_BB_02(monkeypatch):
    added, notified = [], []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: added.append((a, kw)))
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: notified.append((a, kw)))
    spk = SimpleNamespace(user_id=10)
    sub = SimpleNamespace(pk=1)
    user = SimpleNamespace(pk=2)
    form = _make_form(has_data=True, speaker=spk, cleaned_data={"locale": "de"})
    res = AddSpeakerForm.add_speaker_to(form, sub, user=user)
    assert res is spk
    assert added == [((sub, spk), {"log_user": user})]
    assert notified == [((sub, spk), {"locale": "de"})]
    assert form.invites == []

def test_V2_173_BB_03(monkeypatch):
    added, notified = [], []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: added.append((a, kw)))
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: notified.append((a, kw)))
    spk = SimpleNamespace(user_id=11)
    sub = SimpleNamespace(pk=1)
    form = _make_form(has_data=True, speaker=spk, cleaned_data={"locale": ""})
    res = AddSpeakerForm.add_speaker_to(form, sub)
    assert res is spk
    assert added == [((sub, spk), {"log_user": None})]
    assert notified == [((sub, spk), {"locale": None})]

def test_V2_173_BB_04(monkeypatch):
    added, notified = [], []
    monkeypatch.setattr(sub_forms, "add_speaker", lambda *a, **kw: added.append((a, kw)))
    monkeypatch.setattr(sub_forms, "notify_speaker_added", lambda *a, **kw: notified.append((a, kw)))
    spk = SimpleNamespace(user_id=None)
    sub = SimpleNamespace(pk=1)
    user = SimpleNamespace(pk=3)
    form = _make_form(has_data=True, speaker=spk, cleaned_data={})
    res = AddSpeakerForm.add_speaker_to(form, sub, user=user)
    assert res is spk
    assert added == [((sub, spk), {"log_user": user})]
    assert notified == []
    assert form.invites == [(spk, {"submission": sub, "user": user})]
```
