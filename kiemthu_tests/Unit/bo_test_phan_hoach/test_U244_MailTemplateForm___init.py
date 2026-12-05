# U244 (MailTemplateForm.__init__) — Bộ test Phân hoạch
import pytest
from pretalx.mail.interfaces.forms.template import MailTemplateForm
from tests.factories import EventFactory, MailTemplateFactory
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


pytestmark = pytest.mark.django_db


def test_U244_BB_01():
    event = EventFactory(locales=["en", "de"], content_locales=["en", "de"])
    form = MailTemplateForm(event=event)
    assert form.event == event and form.instance.event == event
    assert form.fields["subject"].required and form.fields["text"].required
    # form has no ``locales`` attribute; locales go to i18n widgets (SAI_BANG_B.md)
    assert form.fields["subject"].widget.enabled_locales == ["en", "de"]


def test_U244_BB_02():
    event, other = EventFactory(), EventFactory()
    template = MailTemplateFactory(event=other)

    class SubForm(MailTemplateForm):
        pass

    SubForm.event = event
    form = SubForm(instance=template)
    assert form.event == event
    assert form.instance.event == other


def test_U244_BB_03():
    with pytest.raises(TypeError, match="MailTemplateForm requires `event`"):
        MailTemplateForm()
