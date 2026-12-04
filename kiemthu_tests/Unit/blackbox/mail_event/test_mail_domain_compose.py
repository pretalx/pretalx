from types import SimpleNamespace as NS

import pytest

from pretalx.mail.domain.compose import build_session_mail_task_data

TPL = NS(pk=1)
S10, S11 = NS(pk=10), NS(pk=11)
SUB20, SLOT30 = NS(pk=20), NS(pk=30)


@pytest.mark.parametrize(
    "contexts, kwargs, recipients, skip",
    [
        ([], {}, [], False),
        ([{"speaker": S10, "submission": None, "slot": None}], {"skip_queue": True},
         [{"speaker_id": 10}], True),
        ([{"speaker": S10, "submission": SUB20}], {}, [{"speaker_id": 10, "submission_id": 20}], False),
        ([{"speaker": S11, "submission": SUB20, "slot": SLOT30}], {},
         [{"speaker_id": 11, "submission_id": 20, "slot_id": 30}], False),
        ([], {}, [], False),
        ([{"speaker": S10}], {}, [{"speaker_id": 10}], False),
        ([{"speaker": S10, "submission": SUB20}, {"speaker": S11, "submission": SUB20, "slot": SLOT30}],
         {"skip_queue": True},
         [{"speaker_id": 10, "submission_id": 20}, {"speaker_id": 11, "submission_id": 20, "slot_id": 30}], True),
    ],
    ids=["U240-BB-01", "U240-BB-02", "U240-BB-03", "U240-BB-04", "U240-BB-06", "U240-BB-07", "U240-BB-08"],
)
def test_build_session_mail_task_data(contexts, kwargs, recipients, skip):
    result = build_session_mail_task_data(template=TPL, recipient_contexts=contexts, **kwargs)
    assert result == {"template_id": 1, "recipients": recipients, "skip_queue": skip}


def test_U240_BB_05():
    with pytest.raises(KeyError, match="speaker"):
        build_session_mail_task_data(template=TPL, recipient_contexts=[{"submission": SUB20}])
