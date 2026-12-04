from types import SimpleNamespace as NS

import pytest
from i18nfield.strings import LazyI18nString

from pretalx.mail.domain.placeholders import (
    BaseRichMailTextPlaceholder,
    TrustedPlainMailTextPlaceholder,
    get_used_placeholders,
)

E = NS(name="Conf")


@pytest.mark.parametrize(
    "args, func, context, expected",
    [
        (["event"], lambda event: event.name, {"event": E, "user": NS()}, "Conf"),
        ([], lambda: "x", {"event": E}, "x"),
        ([], lambda: "x", {}, "x"),
        (["event"], lambda event: "y", {"event": E}, "y"),
    ],
    ids=["U351-BB-01", "U351-BB-02", "U351-BB-04", "U351-BB-05"],
)
def test_trusted_plain_render(args, func, context, expected):
    ph = TrustedPlainMailTextPlaceholder("name", args, func, "sample")
    assert ph.render(context) == expected


def test_U351_BB_03():
    ph = TrustedPlainMailTextPlaceholder("name", ["event"], lambda event: event.name, "s")
    with pytest.raises(KeyError, match="event"):
        ph.render({})


@pytest.mark.parametrize(
    "explanation, expected",
    [(None, ""), ("Tên sự kiện", "Tên sự kiện")],
    ids=["U352-BB-01", "U352-BB-02"],
)
def test_rich_explanation(explanation, expected):
    ph = BaseRichMailTextPlaceholder("x", ["event"], "s", explanation=explanation)
    assert ph.explanation == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        (None, set()),
        ("Hi {name}", {"name"}),
        (LazyI18nString({"en": "Hello {}"}), set()),
        ({"en": "{x} {y} {x}", "de": None}, {"x", "y"}),
        (42, set()),
        ("Hello", set()),
        pytest.param("Hi {name", set(), marks=pytest.mark.xfail(
            reason="NGHI LỖI: chuỗi template lỗi cú pháp gây ValueError không được xử lý",
            strict=True)),
        ("Hello", set()),
        ("Hi {name}", {"name"}),
        ("{a} {b} {a} {}", {"a", "b"}),
    ],
    ids=[f"U142-BB-{i:02d}" for i in range(1, 11)],
)
def test_get_used_placeholders(text, expected):
    assert get_used_placeholders(text) == expected
