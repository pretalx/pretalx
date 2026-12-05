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


# ---------------------------------------------------------------------------
# FormLoggingMixin.form_valid (134-168)
# ---------------------------------------------------------------------------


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


def test_form_logging_mixin_form_valid_new_object_with_get_instance_data(monkeypatch):
    class Base:
        def form_valid(self, form):
            return "created"

    class NewModel:
        def __init__(self):
            self._state = SimpleNamespace(adding=True)
            self.logged = []

        def get_instance_data(self):
            return {"name": "fresh"}

        def log_action(self, action, **kwargs):
            self.logged.append((action, kwargs))

    class View(FormLoggingMixin, Base):
        action = "create"
        request = RequestFactory().post("/")
        request.user = "dave"

    monkeypatch.setattr(generic.messages, "success", lambda req, msg: None)

    obj = NewModel()
    view = View()
    view.object = obj
    form = _make_form(instance=obj, changed=True)

    result = view.form_valid(form)

    assert result == "created"
    assert obj.logged == [(".create", {"person": "dave", "orga": True})]


# ---------------------------------------------------------------------------
# CreateOrUpdateView.get_log_action (190-191)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("permission_action", "expected"),
    (
        ("create", ".create"),
        ("update", ".update"),
    ),
)
def test_create_or_update_view_get_log_action(permission_action, expected):
    view = CreateOrUpdateView()
    view.permission_action = permission_action

    assert view.get_log_action() == expected


# ---------------------------------------------------------------------------
# CRUDView.get_success_url (455-460)
# ---------------------------------------------------------------------------


def test_crud_view_get_success_url_prefers_next_url():
    view = CRUDView()
    view.next_url = "/custom-next/"

    assert view.get_success_url() == "/custom-next/"


@pytest.mark.parametrize(
    ("action", "detail_is_update", "expected_call"),
    (
        ("delete", False, ("list", None)),
        ("update", True, ("list", None)),
        ("create", False, ("detail", "OBJ")),
    ),
)
def test_crud_view_get_success_url_routes_by_action_and_detail_flag(
    monkeypatch, action, detail_is_update, expected_call
):
    view = CRUDView()
    view.next_url = None
    view.action = action
    view.detail_is_update = detail_is_update
    view.object = "OBJ"
    monkeypatch.setattr(
        view,
        "reverse",
        lambda act, instance=None: (act, instance),
    )

    assert view.get_success_url() == expected_call


# ---------------------------------------------------------------------------
# CRUDView.permission_object (520-523)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("is_generic", "expected"),
    (
        (True, "generic-perm-obj"),
        (False, "instance-perm-obj"),
    ),
)
def test_crud_view_permission_object(monkeypatch, is_generic, expected):
    view = CRUDView()
    view.is_generic = is_generic
    monkeypatch.setattr(view, "get_generic_permission_object", lambda: "generic-perm-obj")
    monkeypatch.setattr(view, "get_permission_object", lambda: "instance-perm-obj")

    assert view.permission_object == expected


# ---------------------------------------------------------------------------
# CRUDView.get_back_button (540-541)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("next_url", "expected_url"),
    (
        ("/back-here/", "/back-here/"),
        (None, "/list-url/"),
    ),
)
def test_crud_view_get_back_button(monkeypatch, next_url, expected_url):
    view = CRUDView()
    view.next_url = next_url
    monkeypatch.setattr(view, "reverse", lambda action: "/list-url/")
    monkeypatch.setattr(generic, "back_button", lambda url: f"btn:{url}")

    assert view.get_back_button() == f"btn:{expected_url}"


# ---------------------------------------------------------------------------
# CRUDView.get_url_pattern (629-640)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("detail_is_update", "action", "expected"),
    (
        (False, "list", "items/"),
        (False, "create", "items/new/"),
        (False, "detail", "items/<int:pk>/"),
        (True, "update", "items/<int:pk>/"),
        (False, "update", "items/<int:pk>/edit/"),
        (False, "delete", "items/<int:pk>/delete/"),
        (False, "unknown", None),
    ),
)
def test_crud_view_get_url_pattern(detail_is_update, action, expected):
    class CustomCRUD(CRUDView):
        path_converter = "int"
        lookup_field = "pk"

    CustomCRUD.detail_is_update = detail_is_update

    assert CustomCRUD.get_url_pattern("items", action) == expected


# ---------------------------------------------------------------------------
# OrgaTableMixin.get_queryset (662-670)
# ---------------------------------------------------------------------------


def test_orga_table_mixin_get_queryset_uses_custom_table_base_queryset():
    class CustomTable(PretalxTable):
        @classmethod
        def base_queryset(cls, event, user):
            return ("custom-qs", event, user)

    class Base:
        def get_queryset(self):
            return "super-qs"

    class View(OrgaTableMixin, Base):
        table_class = CustomTable
        request = SimpleNamespace(event="EVT", user="USR")

    assert View().get_queryset() == ("custom-qs", "EVT", "USR")


def test_orga_table_mixin_get_queryset_falls_back_to_super():
    class DefaultTable(PretalxTable):
        pass

    class Base:
        def get_queryset(self):
            return "super-qs"

    class ViewWithDefault(OrgaTableMixin, Base):
        table_class = DefaultTable

    class ViewWithoutTable(OrgaTableMixin, Base):
        table_class = None

    assert ViewWithDefault().get_queryset() == "super-qs"
    assert ViewWithoutTable().get_queryset() == "super-qs"


# ---------------------------------------------------------------------------
# OrgaTableMixin.get_paginate_by (672-685)
# ---------------------------------------------------------------------------


def test_orga_table_mixin_get_paginate_by_returns_none_when_table_class_without_saved_size():
    class View(OrgaTableMixin):
        table_class = PretalxTable

    assert View().get_paginate_by() is None


def test_orga_table_mixin_get_paginate_by_uses_saved_size_clamped():
    class View(OrgaTableMixin):
        table_class = PretalxTable
        _table_page_size = 500
        max_page_size = 100
        request = RequestFactory().get("/")

    assert View().get_paginate_by() == 100


def test_orga_table_mixin_get_paginate_by_prefers_requested_size_over_saved():
    class View(OrgaTableMixin):
        table_class = PretalxTable
        _table_page_size = 25
        max_page_size = 100
        request = RequestFactory().get("/?page_size=40")

    assert View().get_paginate_by() == 40


def test_orga_table_mixin_get_paginate_by_falls_back_to_paginate_by_and_default():
    class ViewWithPaginateBy(OrgaTableMixin):
        table_class = None
        paginate_by = 30
        request = RequestFactory().get("/")

    class ViewDefault(OrgaTableMixin):
        table_class = None
        request = RequestFactory().get("/")

    assert ViewWithPaginateBy().get_paginate_by() == 30
    assert ViewDefault().get_paginate_by() == OrgaTableMixin.DEFAULT_PAGINATION


# ---------------------------------------------------------------------------
# OrgaTableMixin._clamp_page_size (688-693)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("max_page_size", "size", "expected"),
    (
        (50, 120, 50),
        (50, 20, 20),
        (0, 120, 120),
        (None, 120, 120),
    ),
)
def test_orga_table_mixin_clamp_page_size(max_page_size, size, expected):
    view = OrgaTableMixin()
    view.max_page_size = max_page_size

    assert view._clamp_page_size(size) == expected


# ---------------------------------------------------------------------------
# OrgaTableMixin.get_table_kwargs (704-710)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("filterset", "expect_filterset"),
    (
        ("FS", True),
        (None, False),
    ),
)
def test_orga_table_mixin_get_table_kwargs(monkeypatch, filterset, expect_filterset):
    from django_tables2.views import SingleTableMixin

    monkeypatch.setattr(
        SingleTableMixin, "get_table_kwargs", lambda self: {"existing": 1}
    )

    view = OrgaTableMixin()
    view.request = SimpleNamespace(event="EVT", user="USR")
    if filterset is not None:
        view.filterset = filterset

    kwargs = view.get_table_kwargs()

    assert kwargs["existing"] == 1
    assert kwargs["event"] == "EVT"
    assert kwargs["user"] == "USR"
    if expect_filterset:
        assert kwargs["filterset"] == "FS"
    else:
        assert "filterset" not in kwargs


# ---------------------------------------------------------------------------
# OrgaTableMixin.get_table_pagination (712-728)
# ---------------------------------------------------------------------------


def test_orga_table_mixin_get_table_pagination_false_for_dragsort():
    view = OrgaTableMixin()
    table = SimpleNamespace(is_dragsort=True)

    assert view.get_table_pagination(table) is False


def test_orga_table_mixin_get_table_pagination_false_for_print():
    view = OrgaTableMixin()
    view.request = RequestFactory().get("/?paginate=0", HTTP_HX_PRETALX_PRINT="true")
    table = SimpleNamespace(is_dragsort=False)

    assert view.get_table_pagination(table) is False


def test_orga_table_mixin_get_table_pagination_persists_page_size_for_authenticated_user(
    monkeypatch,
):
    from django_tables2.views import SingleTableMixin

    saved_prefs = []

    class DummyPrefs:
        def set(self, key, value, commit=False):
            saved_prefs.append((key, value, commit))

    monkeypatch.setattr(
        SingleTableMixin, "get_table_pagination", lambda self, table: {"per_page": 25}
    )

    view = OrgaTableMixin()
    view.max_page_size = 100
    view.request = RequestFactory().get("/?page_size=25")
    view.request.user = SimpleNamespace(
        is_authenticated=True,
        get_event_preferences=lambda event: DummyPrefs(),
    )
    table = SimpleNamespace(name="talks", event="EVT")

    result = view.get_table_pagination(table)

    assert result == {"per_page": 25}
    assert saved_prefs == [("tables.talks.page_size", 25, True)]


def test_orga_table_mixin_get_table_pagination_skips_preference_when_unauthenticated(
    monkeypatch,
):
    from django_tables2.views import SingleTableMixin

    monkeypatch.setattr(
        SingleTableMixin, "get_table_pagination", lambda self, table: {"per_page": 25}
    )

    view = OrgaTableMixin()
    view.max_page_size = 100
    view.request = RequestFactory().get("/?page_size=25")
    view.request.user = SimpleNamespace(is_authenticated=False)
    table = SimpleNamespace(name="talks")

    assert view.get_table_pagination(table) == {"per_page": 25}
