# U180 (SubmissionSerializer.get_tags) — Bộ test Hộp trắng (C2)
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
