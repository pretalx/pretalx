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
