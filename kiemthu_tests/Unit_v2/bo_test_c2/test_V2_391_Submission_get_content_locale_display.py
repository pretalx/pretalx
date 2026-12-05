from types import SimpleNamespace

from pretalx.submission.models.submission import Submission


def test_V2_391_C2_L489_false_found_in_named_locales():
    """Phủ nhánh L489->L491 (Sai): content_locale có trong named_content_locales."""
    sub = SimpleNamespace(
        content_locale="de",
        event=SimpleNamespace(
            named_content_locales=[("de", "Deutsch")],
            available_content_locales=[],
        ),
    )
    assert Submission.get_content_locale_display(sub) == "Deutsch"


def test_V2_391_C2_L489_true_fallback_to_available_locales():
    """Phủ nhánh L489->L490 (Đúng): content_locale không có trong named_content_locales."""
    sub = SimpleNamespace(
        content_locale="fr",
        event=SimpleNamespace(
            named_content_locales=[("de", "Deutsch")],
            available_content_locales=[("fr", "Français")],
        ),
    )
    assert Submission.get_content_locale_display(sub) == "Français"
