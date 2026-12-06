# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-039` (`SpeakerMergeForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_039_SpeakerMergeForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị các field MERGE_PROFILE_FIELDS | P1: có giá trị; P2: None → '' | — |
| Locale | P1: mã có trong named_locales → tên hiển thị; P2: mã không có → giữ nguyên | — |
| Profile_picture_id | P1: ít nhất một có; P2: cả hai không | — |
| Availabilities | P1: ít nhất một có; P2: cả hai rỗng | — |
| Answers cho câu hỏi speaker active | P1: một hoặc hai bên có; P2: không bên nào | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-039-BB-01` | Phân hoạch | giá trị các field MERGE_PROFILE_FIELDS: P1; locale: P1; profile_picture_id: P1; availabilities: P1; answers cho câu hỏi speaker active: P1 | event named_locales [('en','English'),('de','Deutsch')]; merged.name='M', merged.locale='de', merged có 1 availability, trả lời câu hỏi speaker active q1 'X'; survivor có ảnh, không availability, không trả lời q1 | SpeakerMergeForm(merged=m, survivor=s) | Mục name merged_value='M'; mục locale merged_value=='Deutsch'; biography kind 'markdown', name/email/locale kind 'text'; có mục 'picture' kind 'picture' merged_value None; có mục 'availability' merged_value list 1 phần tử, survivor_value []; có mục 'question_<q1.pk>' label=q1.question, merged_value='X', survivor_value='' | Đúng như kết quả mong đợi | **Pass** |
| `V2-039-BB-02` | Phân hoạch | giá trị các field MERGE_PROFILE_FIELDS: P2; locale: P2; profile_picture_id: P2; availabilities: P2; answers cho câu hỏi speaker active: P2 | survivor.name=None; merged.locale='fr' (không thuộc event); cả hai không ảnh, không availability; câu hỏi q2 active không ai trả lời | SpeakerMergeForm(merged=m, survivor=s) | items có đúng 4 mục name/biography/email/locale; mục name survivor_value=''; mục locale merged_value=='fr'; không có mục 'picture', 'availability', 'question_<q2.pk>' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_039_SpeakerMergeForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_039_SpeakerMergeForm___init.py
"""V2-039 (SpeakerMergeForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): giá trị các field MERGE_PROFILE_FIELDS, locale, profile_picture_id, availabilities, answers cho câu hỏi speaker active
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.person.interfaces.forms import profile as profile_forms
from pretalx.person.interfaces.forms.profile import SpeakerMergeForm


def _event(named_locales=(("en", "English"), ("de", "Deutsch"))):
    return SimpleNamespace(named_locales=list(named_locales))


def _answers(mapping=None):
    mapping = mapping or {}
    items = [SimpleNamespace(question_id=qid, answer_string=ans) for qid, ans in mapping.items()]
    return SimpleNamespace(
        filter=lambda **kwargs: SimpleNamespace(select_related=lambda *args: items)
    )


def _speaker(
    event,
    *,
    name="S",
    biography="",
    email="s@x.org",
    locale="en",
    profile_picture=None,
    availabilities=(),
    answers=None,
):
    return SimpleNamespace(
        event=event,
        name=name,
        biography=biography,
        email=email,
        locale=locale,
        profile_picture_id=profile_picture.pk if profile_picture else None,
        profile_picture=profile_picture,
        availabilities=SimpleNamespace(all=lambda: list(availabilities)),
        answers=_answers(answers),
    )


def _items(form):
    return {item["field"].name: item for item in form.items}


def test_V2_039_BB_01(monkeypatch):
    event = _event()
    q1 = SimpleNamespace(pk=1, question="Dietary?")
    monkeypatch.setattr(profile_forms, "active_questions", lambda ev, target=None: [q1])
    monkeypatch.setattr(
        profile_forms, "cfp_field_label", lambda ev, field, default=None: default
    )

    merged = _speaker(
        event,
        name="M",
        locale="de",
        biography="bio",
        email="m@x.org",
        availabilities=[SimpleNamespace(pk=11)],
        answers={q1.pk: "X"},
    )
    survivor = _speaker(
        event,
        name="S",
        profile_picture=SimpleNamespace(pk=99),
    )

    items = _items(SpeakerMergeForm(merged=merged, survivor=survivor))

    assert items["name"]["merged"] == "M"
    assert items["locale"]["merged"] == "Deutsch"
    assert items["biography"]["kind"] == "markdown"
    assert {items[k]["kind"] for k in ("name", "email", "locale")} == {"text"}
    assert items["picture"]["kind"] == "picture"
    assert items["picture"]["merged"] is None
    assert len(items["availability"]["merged"]) == 1
    assert items["availability"]["survivor"] == []
    q_item = items[f"question_{q1.pk}"]
    assert (q_item["label"], q_item["merged"], q_item["survivor"]) == (q1.question, "X", "")


def test_V2_039_BB_02(monkeypatch):
    event = _event()
    q2 = SimpleNamespace(pk=2, question="Unused?")
    monkeypatch.setattr(profile_forms, "active_questions", lambda ev, target=None: [q2])
    monkeypatch.setattr(
        profile_forms, "cfp_field_label", lambda ev, field, default=None: default
    )

    merged = _speaker(event, name="M", locale="fr", biography="bio", email="m@x.org")
    survivor = _speaker(event, name=None, biography="", email="", locale="en")

    items = _items(SpeakerMergeForm(merged=merged, survivor=survivor))

    assert list(items) == ["name", "biography", "email", "locale"]
    assert items["name"]["survivor"] == ""
    assert items["locale"]["merged"] == "fr"
    assert not {"picture", "availability", f"question_{q2.pk}"} & set(items)
```
