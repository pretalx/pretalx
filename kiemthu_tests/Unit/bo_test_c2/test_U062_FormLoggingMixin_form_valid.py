# U062 (FormLoggingMixin.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.common.views import generic
from pretalx.common.views.generic import (
    CRUDView,
    CreateOrUpdateView,
    FormLoggingMixin,
    OrgaTableMixin,
)
from pretalx.common.tables.table import PretalxTable


pytestmark = pytest.mark.unit

def _make_form(*, instance=None, changed=True):
    saved = []

    def save():
        saved.append(instance)

    return SimpleNamespace(
        instance=instance,
        save=save,
        has_changed=lambda: changed,
        saved=saved,
    )


def test_form_logging_mixin_form_valid_skip_logging_without_super(monkeypatch):
    class View(FormLoggingMixin):
        action = "create"
        request = RequestFactory().post("/")
        object = None

        def get_success_url(self):
            return "/done/"

    view = View()
    instance = SimpleNamespace(pk=1)
    form = _make_form(instance=instance)

    response = view.form_valid(form, skip_logging=True)

    assert response.status_code == 302
    assert response["Location"] == "/done/"
    assert view.object is instance
    assert form.saved == [instance]


def test_form_logging_mixin_form_valid_skip_logging_with_super():
    class Base:
        def form_valid(self, form):
            return "super-result"

    class View(FormLoggingMixin, Base):
        request = RequestFactory().post("/")
        object = None

    view = View()
    form = _make_form()

    assert view.form_valid(form, skip_logging=True) == "super-result"


def test_form_logging_mixin_form_valid_logs_old_and_new_data_with_super(monkeypatch):
    class Base:
        def form_valid(self, form):
            return "super-saved"

    class DummyModel:
        class objects:
            @staticmethod
            def get(pk):
                return SimpleNamespace(get_instance_data=lambda: {"title": f"old-{pk}"})

        def __init__(self, pk, adding=False):
            self.pk = pk
            self._state = SimpleNamespace(adding=adding)
            self.logged = []

        def get_instance_data(self):
            return {"title": "new"}

        def log_action(self, action, **kwargs):
            self.logged.append((action, kwargs))

    class View(FormLoggingMixin, Base):
        action = "update"
        request = RequestFactory().post("/")
        request.user = "alice"

    success_calls = []
    monkeypatch.setattr(
        generic.messages,
        "success",
        lambda req, msg: success_calls.append((req, msg)),
    )

    obj = DummyModel(pk=42, adding=False)
    view = View()
    view.object = obj
    form = _make_form(instance=obj, changed=True)

    result = view.form_valid(form)

    assert result == "super-saved"
    assert len(success_calls) == 1
    assert success_calls[0][0] is view.request
    assert obj.logged == [
        (
            ".update",
            {
                "person": "alice",
                "orga": True,
                "old_data": {"title": "old-42"},
                "new_data": {"title": "new"},
            },
        )
    ]


def test_form_logging_mixin_form_valid_without_super_without_message_and_no_log(
    monkeypatch,
):
    class View(FormLoggingMixin):
        action = "unknown"
        request = RequestFactory().post("/")
        request.user = "bob"
        object = None

        def get_success_url(self):
            return "/next/"

    success_calls = []
    monkeypatch.setattr(
        generic.messages,
        "success",
        lambda req, msg: success_calls.append((req, msg)),
    )

    instance = SimpleNamespace(pk=7)  # no log_action, no get_instance_data
    view = View()
    form = _make_form(instance=instance, changed=False)

    response = view.form_valid(form)

    assert response.status_code == 302
    assert response["Location"] == "/next/"
    assert success_calls == []


def test_form_logging_mixin_form_valid_logs_without_instance_data(monkeypatch):
    class Base:
        def form_valid(self, form):
            return "ok"

    class LogOnlyObject:
        def __init__(self):
            self.logged = []

        def log_action(self, action, **kwargs):
            self.logged.append((action, kwargs))

    class View(FormLoggingMixin, Base):
        action = "create"
        request = RequestFactory().post("/")
        request.user = "carol"

    monkeypatch.setattr(generic.messages, "success", lambda req, msg: None)

    obj = LogOnlyObject()
    view = View()
    view.object = obj
    form = _make_form(instance=obj, changed=True)

    result = view.form_valid(form)

    assert result == "ok"
    assert obj.logged == [(".create", {"person": "carol", "orga": True})]
