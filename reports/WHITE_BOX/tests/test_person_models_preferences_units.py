import pytest

from pretalx.person.models.preferences import UserEventPreferences

pytestmark = pytest.mark.unit


def _make_prefs(preferences):
    prefs = UserEventPreferences.__new__(UserEventPreferences)
    prefs.preferences = preferences
    return prefs


def test_retrieve_parent_returns_root_for_single_key():
    prefs = _make_prefs({"theme": "dark"})

    parent, key = prefs._retrieve_parent("theme")

    assert parent is prefs.preferences
    assert key == "theme"


def test_retrieve_parent_traverses_existing_nested_dicts():
    nested = {"notifications": {"email": True}}
    prefs = _make_prefs(nested)

    parent, key = prefs._retrieve_parent("notifications.email")

    assert parent is nested["notifications"]
    assert key == "email"


def test_retrieve_parent_returns_none_for_missing_intermediate_without_create():
    prefs = _make_prefs({})

    parent, key = prefs._retrieve_parent("a.b.c", create=False)

    assert parent is None
    assert key == "c"


def test_retrieve_parent_creates_missing_intermediate_dicts_when_create_true():
    data = {}
    prefs = _make_prefs(data)

    parent, key = prefs._retrieve_parent("a.b.c", create=True)

    assert parent is data["a"]["b"]
    assert key == "c"


def test_retrieve_parent_returns_none_for_leaf_node_without_create():
    prefs = _make_prefs({"a": "leaf"})

    parent, key = prefs._retrieve_parent("a.b", create=False)

    assert parent is None
    assert key == "b"


def test_retrieve_parent_raises_type_error_for_leaf_node_with_create():
    prefs = _make_prefs({"a": {"b": 123}})

    with pytest.raises(
        TypeError, match="Key 'a.b' is a leaf node; cannot assign new keys"
    ):
        prefs._retrieve_parent("a.b.c", create=True)
