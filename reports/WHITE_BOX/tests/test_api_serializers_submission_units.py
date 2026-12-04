from types import SimpleNamespace

import pytest

from pretalx.api.serializers.submission import SubmissionSerializer

pytestmark = pytest.mark.unit


def _submission_obj(*, tags=(), resources=()):
    return SimpleNamespace(
        tags=SimpleNamespace(all=lambda: list(tags)),
        resources=SimpleNamespace(all=lambda: list(resources)),
    )


@pytest.mark.parametrize(
    ("public_tags", "expected_pks"),
    (
        (True, [1]),
        (False, [1, 2]),
    ),
)
def test_submission_serializer_get_tags_returns_pks(
    monkeypatch, public_tags, expected_pks
):
    tags = [
        SimpleNamespace(pk=1, is_public=True),
        SimpleNamespace(pk=2, is_public=False),
    ]
    serializer = SubmissionSerializer(context={"public_tags": public_tags})
    monkeypatch.setattr(serializer, "get_extra_flex_field", lambda name: None)

    assert serializer.get_tags(_submission_obj(tags=tags)) == expected_pks


def test_submission_serializer_get_tags_uses_expanded_serializer(monkeypatch):
    tags = [SimpleNamespace(pk=1, is_public=True)]
    serializer = SubmissionSerializer(context={})
    expanded = SimpleNamespace(
        to_representation=lambda items: [{"id": item.pk} for item in items]
    )
    monkeypatch.setattr(serializer, "get_extra_flex_field", lambda name: expanded)

    assert serializer.get_tags(_submission_obj(tags=tags)) == [{"id": 1}]


@pytest.mark.parametrize(
    ("public_resources", "expected_pks"),
    (
        (True, [2, 1]),
        (False, [2, 3, 1]),
    ),
)
def test_submission_serializer_get_resources_filters_sorts_and_returns_pks(
    monkeypatch, public_resources, expected_pks
):
    resources = [
        SimpleNamespace(pk=1, url="/r1", is_public=True, link="https://b.example"),
        SimpleNamespace(pk=2, url="/r2", is_public=True, link=None),
        SimpleNamespace(pk=3, url="/r3", is_public=False, link="https://a.example"),
        SimpleNamespace(pk=4, url="", is_public=True, link="https://ignored.example"),
    ]
    serializer = SubmissionSerializer(
        context={"public_resources": public_resources}
    )
    monkeypatch.setattr(serializer, "get_extra_flex_field", lambda name: None)

    assert (
        serializer.get_resources(_submission_obj(resources=resources)) == expected_pks
    )


def test_submission_serializer_get_resources_uses_expanded_serializer(monkeypatch):
    resources = [SimpleNamespace(pk=1, url="/r1", is_public=True, link="https://a")]
    serializer = SubmissionSerializer(context={})
    expanded = SimpleNamespace(
        to_representation=lambda items: [{"id": item.pk} for item in items]
    )
    monkeypatch.setattr(serializer, "get_extra_flex_field", lambda name: expanded)

    assert serializer.get_resources(_submission_obj(resources=resources)) == [{"id": 1}]
