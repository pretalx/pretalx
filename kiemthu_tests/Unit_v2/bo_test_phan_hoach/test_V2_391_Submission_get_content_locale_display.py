from types import SimpleNamespace

from pretalx.submission.models.submission import Submission


def _make_submission(locale, named, available):
    return SimpleNamespace(
        content_locale=locale,
        event=SimpleNamespace(
            named_content_locales=named,
            available_content_locales=available,
        ),
    )


def test_V2_391_BB_01_locale_in_named_content_locales():
    sub = _make_submission(
        "en",
        named=[("en", "English")],
        available=[("en", "English"), ("vi", "Vietnamese")],
    )
    assert Submission.get_content_locale_display(sub) == "English"


def test_V2_391_BB_02_locale_in_available_content_locales():
    sub = _make_submission(
        "vi",
        named=[("en", "English")],
        available=[("en", "English"), ("vi", "Vietnamese")],
    )
    assert Submission.get_content_locale_display(sub) == "Vietnamese"


def test_V2_391_BB_03_locale_unknown_fallback_to_code():
    sub = _make_submission(
        "xx",
        named=[("en", "English")],
        available=[("en", "English")],
    )
    assert Submission.get_content_locale_display(sub) == "xx"
