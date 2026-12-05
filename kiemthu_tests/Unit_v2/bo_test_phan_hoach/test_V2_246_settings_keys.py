"""V2-246 (settings_keys) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: số form, form.Meta.json_fields, form.Meta.hierarkey_fields, form.Meta (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U231 (settings_keys) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('forms, expected', [([_make_form({'a': 'p'}, ('b',))], ['p.a', 'settings.b']), ([_make_form()], [])], ids=['U231-BB-01', 'U231-BB-02'])
def test_settings_keys(forms, expected):
    assert settings_keys(*forms) == expected


def test_U231_BB_03():
    with pytest.raises(AttributeError):
        settings_keys(object)
