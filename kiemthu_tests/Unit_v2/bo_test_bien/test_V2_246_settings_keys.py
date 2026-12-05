"""V2-246 (settings_keys) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: số form (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U231 (settings_keys) — Bộ test Biên & Cận biên


from types import SimpleNamespace


import pytest


from django.core.files import File


from django.core.files.base import ContentFile


from django.db.models import ManyToManyField


from django.utils.html import escape


from i18nfield.strings import LazyI18nString


from pretalx.common.language import get_locale_name


from pretalx.common.log import (
    activitylog_object_parts,
    resolve_log_changes,
    settings_form_fields,
    settings_keys,
    settings_snapshot,
)


from pretalx.common.models import ActivityLog


from pretalx.event.models import Event


from pretalx.person.models import SpeakerProfile


from tests.factories import (
    AnswerFactory,
    AnswerOptionFactory,
    EventFactory,
    MailTemplateFactory,
    QuestionFactory,
    QueuedMailFactory,
    ReviewFactory,
    RoomFactory,
    SubmissionCommentFactory,
    SubmissionFactory,
    TagFactory,
    TrackFactory,
    UserFactory,
)


def _make_form(json_fields=None, hierarkey_fields=None):
    attrs = {}
    if json_fields is not None:
        attrs["json_fields"] = json_fields
    if hierarkey_fields is not None:
        attrs["hierarkey_fields"] = hierarkey_fields
    return type("DynForm", (), {"Meta": type("Meta", (), attrs)})


@pytest.mark.parametrize('forms, expected', [([], []), ([_make_form({'heading_font': 'display_settings'})], ['display_settings.heading_font']), ([_make_form({'a': 'p'}, ('b',)), _make_form(hierarkey_fields=('c',))], ['p.a', 'settings.b', 'settings.c'])], ids=['U231-BB-04', 'U231-BB-05', 'U231-BB-06'])
def test_settings_keys(forms, expected):
    assert settings_keys(*forms) == expected
