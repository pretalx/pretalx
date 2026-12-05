"""V2-074 (settings_snapshot) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): forms / settings_keys, path ∈ data (cột JSON), path ∉ data (hierarkey settings)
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

def _make_form(json_fields=None, hierarkey_fields=None):
    attrs = {}
    if json_fields is not None:
        attrs["json_fields"] = json_fields
    if hierarkey_fields is not None:
        attrs["hierarkey_fields"] = hierarkey_fields
    return type("DynForm", (), {"Meta": type("Meta", (), attrs)})

@pytest.mark.django_db
def test_U116_BB_01():
    event = EventFactory(display_settings={"heading_font": "Foo", "text_font": ""})
    event.settings.mail_from = "a@b.org"
    form = _make_form({"heading_font": "display_settings"}, ("mail_from",))
    data = settings_snapshot(event, form)
    assert data["display_settings.heading_font"] == "Foo"
    assert "heading_font" not in data["display_settings"]
    assert "text_font" in data["display_settings"]
    assert data["settings.mail_from"] == "a@b.org"

@pytest.mark.django_db
def test_U116_BB_02():
    event = EventFactory(display_settings={}, locales=["en"])
    event.settings.review_help_text = LazyI18nString({"en": "Hi", "de": "Hallo"})
    form = _make_form({"heading_font": "display_settings"}, ("review_help_text",))
    data = settings_snapshot(event, form)
    default_val = Event._meta.get_field("display_settings").default().get("heading_font")
    assert data["display_settings.heading_font"] == default_val
    # SAI_BANG: chỉ LazyGettextProxy mới bị lọc theo locale; dict lưu sẵn giữ nguyên
    assert data["settings.review_help_text"] == {"en": "Hi", "de": "Hallo"}

@pytest.mark.django_db
def test_U116_BB_03(mocker, tmp_path):
    event = EventFactory()
    mocker.patch.object(event, "get_instance_data", return_value={"display_settings": None})
    mocker.patch.object(
        Event, "settings", new_callable=mocker.PropertyMock,
        return_value=SimpleNamespace(some_file=File(ContentFile(b"x"), name="x/y.pdf")),
    )
    form = _make_form({"heading_font": "display_settings"}, ("some_file",))
    data = settings_snapshot(event, form)
    default_val = Event._meta.get_field("display_settings").default().get("heading_font")
    assert data["display_settings.heading_font"] == default_val
    assert data["display_settings"] == {}
    assert data["settings.some_file"] == "x/y.pdf"

@pytest.mark.django_db
def test_U116_BB_04(mocker):
    event = EventFactory()
    raw = {"name": {"en": "E"}, "display_settings": {"heading_font": "Foo"}}
    mocker.patch.object(event, "get_instance_data", return_value=raw)
    assert settings_snapshot(event) == raw
