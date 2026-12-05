"""V2-293 (BaseEventExtraLinkFormSet.save_new) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): commit, self.role
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django import forms

from django.conf import settings

from pretalx.orga.forms.widgets import FontSelect

from pretalx.event.interfaces.forms import event as mod

from pretalx.event.interfaces.forms.event import (
    EventFooterLinkFormset,
    EventForm,
    EventWizardOrganiserForm,
    EventWizardPluginForm,
)

from pretalx.event.models import Event, Organiser

from pretalx.event.models.event import EventExtraLink

from tests.factories import OrganiserFactory, SubmissionTypeFactory, TrackFactory

from tests.factories import EventFactory, OrganiserFactory, UserFactory

@pytest.fixture
def organiser(db):
    return OrganiserFactory()

@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")

@pytest.fixture
def user(db):
    return UserFactory()

FONT = {"src": "x"}

@pytest.fixture
def fonts(mocker):
    return lambda value: mocker.patch.object(mod, "get_fonts", return_value=value)

@pytest.fixture
def hidden_locale(mocker):
    def _setup(code, in_plugins):
        mocker.patch.object(settings, "LANGUAGES", [*settings.LANGUAGES, (code, code)])
        info = {**settings.LANGUAGES_INFORMATION, code: {"code": code, "name": code, "natural_name": code, "visible": False}}
        mocker.patch.object(settings, "LANGUAGES_INFORMATION", info)
        mocker.patch.object(
            Event, "plugin_locales", new_callable=mocker.PropertyMock,
            return_value=[code] if in_plugins else [],
        )
    return _setup

def _locale_codes(form):
    return [c[0] for c in form.fields["locales"].choices]

def _signup_form(event, mocker, use_tracks):
    mocker.patch.object(mod, "get_fonts", return_value={})
    event.feature_flags["use_tracks"] = use_tracks
    return EventForm(instance=event)

def _plugin(module):
    return SimpleNamespace(module=module, name=module.upper())

@pytest.fixture
def grouped(mocker):
    return lambda value: mocker.patch.object(mod, "get_all_plugins_grouped", return_value=value)

@pytest.mark.django_db
@pytest.mark.parametrize("commit", [True, False], ids=["U350-BB-01", "U350-BB-02"])
def test_extra_link_save_new(event, commit):
    data = {
        "extra_links-TOTAL_FORMS": "1", "extra_links-INITIAL_FORMS": "0",
        "extra_links-0-label_0": "Imprint", "extra_links-0-url": "https://x.org",
    }
    formset = EventFooterLinkFormset(data=data, instance=event, event=event, prefix="extra_links")
    form = formset.forms[0]
    assert form.is_valid(), form.errors
    before = EventExtraLink.objects.count()
    instance = formset.save_new(form, commit=commit)
    assert instance.role == "footer"
    if commit:
        assert instance.pk is not None
    else:
        assert instance.pk is None
        assert EventExtraLink.objects.count() == before
