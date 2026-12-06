"""V2-246 (settings_keys) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số form
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): form.Meta.json_fields, form.Meta.hierarkey_fields, form.Meta
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_form(json_fields=None, hierarkey_fields=None):
    attrs = {}
    if json_fields is not None:
        attrs["json_fields"] = json_fields
    if hierarkey_fields is not None:
        attrs["hierarkey_fields"] = hierarkey_fields
    return type("DynForm", (), {"Meta": type("Meta", (), attrs)})

@pytest.mark.parametrize('forms, expected', [([_make_form({'a': 'p'}, ('b',))], ['p.a', 'settings.b']), ([_make_form()], [])], ids=['V2-246-BB-01', 'V2-246-BB-02'])
def test_settings_keys(forms, expected):
    assert settings_keys(*forms) == expected

def test_V2_246_BB_03():
    with pytest.raises(AttributeError):
        settings_keys(object)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('forms, expected', [([], []), ([_make_form({'heading_font': 'display_settings'})], ['display_settings.heading_font']), ([_make_form({'a': 'p'}, ('b',)), _make_form(hierarkey_fields=('c',))], ['p.a', 'settings.b', 'settings.c'])], ids=['V2-246-BB-04', 'V2-246-BB-05', 'V2-246-BB-06'])
def test_settings_keys_bva(forms, expected):
    assert settings_keys(*forms) == expected
