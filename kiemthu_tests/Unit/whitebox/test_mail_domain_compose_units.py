from types import SimpleNamespace

import pytest

from pretalx.mail.domain.compose import build_session_mail_task_data

pytestmark = pytest.mark.unit


def test_build_session_mail_task_data_empty_contexts():
    template = SimpleNamespace(pk=7)

    result = build_session_mail_task_data(template=template, recipient_contexts=[])

    assert result == {
        "template_id": 7,
        "recipients": [],
        "skip_queue": False,
    }


def test_build_session_mail_task_data_includes_optional_submission_and_slot():
    template = SimpleNamespace(pk=12)
    recipient_contexts = [
        {"speaker": SimpleNamespace(pk=1)},
        {
            "speaker": SimpleNamespace(pk=2),
            "submission": SimpleNamespace(pk=20),
            "slot": SimpleNamespace(pk=200),
        },
        {
            "speaker": SimpleNamespace(pk=3),
            "submission": None,
            "slot": None,
        },
    ]

    result = build_session_mail_task_data(
        template=template,
        recipient_contexts=recipient_contexts,
        skip_queue=True,
    )

    assert result == {
        "template_id": 12,
        "recipients": [
            {"speaker_id": 1},
            {"speaker_id": 2, "submission_id": 20, "slot_id": 200},
            {"speaker_id": 3},
        ],
        "skip_queue": True,
    }
