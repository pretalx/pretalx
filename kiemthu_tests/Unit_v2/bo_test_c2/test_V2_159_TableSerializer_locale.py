from types import SimpleNamespace

from pretalx.common.tables.export import ALL_LOCALES, TableSerializer


def _obj(options, all_locales, locales=("en", "de"), default_locale="en"):
    return SimpleNamespace(
        event=SimpleNamespace(locales=list(locales), locale=default_locale),
        options=options,
        all_locales=all_locales,
    )


def test_c2_l75_true_locale_in_event_locales():
    """Nhánh L75->L76 (Đúng): locale thuộc self.event.locales."""
    obj = _obj({"locale": "de"}, all_locales=False)
    assert TableSerializer.locale.func(obj) == "de"


def test_c2_l77_true_all_locales_with_none():
    """Nhánh L75->L77 (Sai) và L77->L78 (Đúng với locale=None)."""
    obj = _obj({}, all_locales=True)
    assert TableSerializer.locale.func(obj) is None


def test_c2_l77_true_all_locales_with_all_locales_constant():
    """Nhánh L75->L77 (Sai) và L77->L78 (Đúng với locale=ALL_LOCALES)."""
    obj = _obj({"locale": ALL_LOCALES}, all_locales=True)
    assert TableSerializer.locale.func(obj) is None


def test_c2_l77_false_all_locales_disabled():
    """Nhánh L75->L77 (Sai) và L77->L79 (Sai do all_locales=False)."""
    obj = _obj({"locale": ALL_LOCALES}, all_locales=False)
    assert TableSerializer.locale.func(obj) == "en"


def test_c2_l77_false_unknown_locale():
    """Nhánh L75->L77 (Sai) và L77->L79 (Sai do locale không nằm trong (None, ALL_LOCALES))."""
    obj = _obj({"locale": "vi"}, all_locales=True)
    assert TableSerializer.locale.func(obj) == "en"
