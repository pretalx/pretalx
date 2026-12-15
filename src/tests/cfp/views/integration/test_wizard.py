# SPDX-FileCopyrightText: 2026-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms
import datetime as dt
import json
from urllib.parse import urlparse

import pytest
from django.contrib.messages import get_messages
from django.core import mail as djmail
from django.core.cache import cache
from django.http.request import QueryDict
from django.utils.timezone import now
from django_scopes import scope, scopes_disabled

from pretalx.submission.models import Submission, SubmissionStates
from pretalx.submission.models.question import QuestionRequired, QuestionVariant
from tests.cfp.views.conftest import get_response_and_url, info_data, start_wizard
from tests.factories import (
    EventFactory,
    QuestionFactory,
    ResourceFactory,
    SpeakerFactory,
    SubmissionFactory,
    SubmissionInvitationFactory,
    SubmitterAccessCodeFactory,
    UserFactory,
)

pytestmark = [pytest.mark.integration, pytest.mark.django_db]


def test_submit_start_redirects_to_info_step_with_query_params(
    client, cfp_event, cfp_track
):
    sub_type = cfp_event.cfp.default_type
    params = QueryDict(f"track={cfp_track.pk}&submission_type={sub_type.pk}-slug")
    url = f"/{cfp_event.slug}/submit/?{params.urlencode()}"

    response, current_url = get_response_and_url(client, url, method="GET")

    assert response.status_code == 200
    parsed = urlparse(current_url)
    assert parsed.path.endswith("/info/")
    assert QueryDict(parsed.query) == params
    assert client.get(current_url.replace("info", "wrooooong")).status_code == 404


@pytest.mark.parametrize(
    "cfp_kwargs",
    (
        {"deadline": now() - dt.timedelta(days=1)},
        {"deadline": None, "opening": now() + dt.timedelta(days=1)},
    ),
    ids=["after_deadline", "before_opening"],
)
def test_wizard_cfp_closed_redirects(client, cfp_kwargs):
    event = EventFactory(**{f"cfp__{k}": v for k, v in cfp_kwargs.items()})
    user = UserFactory()
    client.force_login(user)

    response, url = start_wizard(client, event)

    assert "/info/" not in url


def test_wizard_valid_access_code_bypasses_closed_cfp(client):
    event = EventFactory(cfp__deadline=now() - dt.timedelta(days=1))
    valid_code = SubmitterAccessCodeFactory(event=event)
    expired_code = SubmitterAccessCodeFactory(
        event=event, valid_until=now() - dt.timedelta(hours=1)
    )

    _, url = start_wizard(client, event, access_code=expired_code)
    assert "/info/" not in url

    _, url = start_wizard(client, event, access_code=valid_code)
    assert "/info/" in url


def test_wizard_restricted_types_need_matching_access_code(client):
    event = EventFactory()
    with scopes_disabled():
        event.submission_types.update(requires_access_code=True)
        access_code = SubmitterAccessCodeFactory(event=event)
        access_code.submission_types.add(event.cfp.default_type)

    response, url = start_wizard(client, event)
    assert "/info/" not in url
    assert "Proposals are closed" in response.content.decode()

    _, url = start_wizard(client, event, access_code=access_code)
    assert "/info/" in url


def test_wizard_invalid_steps_stay_and_reviewer_questions_are_hidden(
    client, cfp_event, cfp_user
):
    with scopes_disabled():
        QuestionFactory(
            event=cfp_event,
            question="What is your favourite colour?",
            variant=QuestionVariant.STRING,
            target="submission",
            question_required=QuestionRequired.REQUIRED,
            position=1,
        )
        QuestionFactory(
            event=cfp_event,
            question="Reviewer only question",
            variant=QuestionVariant.STRING,
            target="reviewer",
            question_required=QuestionRequired.REQUIRED,
            position=4,
        )
    client.force_login(cfp_user)
    _, info_url = start_wizard(client, cfp_event)

    _, url = get_response_and_url(client, info_url, data=info_data(cfp_event, title=""))
    assert "/info/" in url

    response, questions_url = get_response_and_url(
        client, info_url, data=info_data(cfp_event)
    )
    assert "/questions/" in questions_url
    content = response.content.decode()
    assert "What is your favourite colour?" in content
    assert "Reviewer only question" not in content

    response, url = get_response_and_url(client, questions_url, data={})
    assert "/questions/" in url
    assert "We had trouble saving your input" in response.content.decode()


def test_wizard_additional_speaker_mail_fail_no_crash(client):
    event = EventFactory(
        cfp__deadline=now() + dt.timedelta(days=30),
        mail_settings={"smtp_use_custom": True},
    )
    user = UserFactory()
    djmail.outbox = []
    client.force_login(user)
    _, info_url = start_wizard(client, event)

    data = info_data(event, additional_speaker="fail@example.com")
    _, profile_url = get_response_and_url(client, info_url, data=data)
    profile_data = {"name": "Jane Doe", "biography": "bio"}
    _, final_url = get_response_and_url(client, profile_url, data=profile_data)

    assert "/me/submissions/" in final_url
    with scope(event=event):
        assert Submission.objects.count() == 1
    assert len(djmail.outbox) == 0


def test_wizard_draft_parks_additional_speakers_until_submitted(
    client, cfp_event, cfp_user, django_capture_on_commit_callbacks
):
    djmail.outbox = []
    client.force_login(cfp_user)
    _, info_url = start_wizard(client, cfp_event)

    data = info_data(
        cfp_event,
        additional_speaker="park-me@example.com, also-me@example.com",
        action="draft",
    )
    response, _ = get_response_and_url(client, info_url, data=data)

    assert response.status_code == 200
    with scope(event=cfp_event):
        draft = Submission.all_objects.get(event=cfp_event)
        assert draft.state == SubmissionStates.DRAFT
        assert draft.draft_additional_speakers == [
            "park-me@example.com",
            "also-me@example.com",
        ]
        assert draft.invitations.count() == 0
    assert djmail.outbox == []

    restart_url = f"/{cfp_event.slug}/submit/restart-{draft.code}/"
    response, info_url = get_response_and_url(client, restart_url, method="GET")
    # The parked addresses must show up in the rendered form so the speaker
    # can see/edit them before re-submitting.
    assert b"park-me@example.com, also-me@example.com" in response.content

    data = info_data(
        cfp_event,
        title=draft.title,
        additional_speaker="park-me@example.com, also-me@example.com",
    )
    _, profile_url = get_response_and_url(client, info_url, data=data)
    profile_data = {"name": "Jane Doe", "biography": "bio"}
    with django_capture_on_commit_callbacks(execute=True):
        _, final_url = get_response_and_url(client, profile_url, data=profile_data)

    assert "/me/submissions/" in final_url
    with scope(event=cfp_event):
        draft.refresh_from_db()
        assert draft.state == SubmissionStates.SUBMITTED
        assert draft.draft_additional_speakers == []
        invited = set(draft.invitations.values_list("email", flat=True))
    assert invited == {"park-me@example.com", "also-me@example.com"}
    recipients = sorted(r for m in djmail.outbox for r in m.to)
    assert recipients == [
        "also-me@example.com",
        "park-me@example.com",
        "testuser@example.com",
    ]


def test_wizard_dedraft_skips_already_invited(
    client, cfp_event, cfp_user, django_capture_on_commit_callbacks
):
    djmail.outbox = []
    with scopes_disabled():
        draft = SubmissionFactory(event=cfp_event, state=SubmissionStates.DRAFT)
        speaker = SpeakerFactory(event=cfp_event, user=cfp_user)
        draft.speakers.add(speaker)
        SubmissionInvitationFactory(submission=draft, email="existing@example.com")
    client.force_login(cfp_user)

    restart_url = f"/{cfp_event.slug}/submit/restart-{draft.code}/"
    _, info_url = get_response_and_url(client, restart_url, method="GET")
    assert "/info/" in info_url

    data = info_data(
        cfp_event,
        title=draft.title,
        additional_speaker="existing@example.com, fresh@example.com",
    )
    _, profile_url = get_response_and_url(client, info_url, data=data)
    profile_data = {"name": "Jane Doe", "biography": "bio"}
    with django_capture_on_commit_callbacks(execute=True):
        _, final_url = get_response_and_url(client, profile_url, data=profile_data)

    assert "/me/submissions/" in final_url
    with scope(event=cfp_event):
        draft.refresh_from_db()
        assert draft.state == SubmissionStates.SUBMITTED
        invited = set(draft.invitations.values_list("email", flat=True))
    assert invited == {"existing@example.com", "fresh@example.com"}
    # The pre-existing invitation was created without sending and must not be
    # re-sent; the fresh one fires once.
    recipients = [r for m in djmail.outbox for r in m.to]
    assert recipients.count("fresh@example.com") == 1
    assert "existing@example.com" not in recipients


def test_wizard_dedraft_updates_existing_resource_in_place(client, cfp_user):
    event = EventFactory(
        cfp__deadline=now() + dt.timedelta(days=30),
        cfp__fields={"resources": {"visibility": "optional"}},
    )
    with scopes_disabled():
        draft = SubmissionFactory(event=event, state=SubmissionStates.DRAFT)
        speaker = SpeakerFactory(event=event, user=cfp_user)
        draft.speakers.add(speaker)
        resource = ResourceFactory(
            submission=draft,
            link="https://example.com/slides.pdf",
            description="Old description",
        )
    client.force_login(cfp_user)

    restart_url = f"/{event.slug}/submit/restart-{draft.code}/"
    _, info_url = get_response_and_url(client, restart_url, method="GET")

    data = info_data(event, title=draft.title)
    data.update(
        {
            "resource-TOTAL_FORMS": "1",
            "resource-INITIAL_FORMS": "1",
            "resource-0-id": str(resource.pk),
            "resource-0-description": "New description",
            "resource-0-link": "https://example.com/slides.pdf",
        }
    )
    _, profile_url = get_response_and_url(client, info_url, data=data)
    profile_data = {"name": "Jane Doe", "biography": "bio"}
    _, final_url = get_response_and_url(client, profile_url, data=profile_data)

    assert "/me/submissions/" in final_url
    with scope(event=event):
        draft.refresh_from_db()
        assert draft.state == SubmissionStates.SUBMITTED
        resources = list(draft.resources.all())
    assert len(resources) == 1
    assert resources[0].pk == resource.pk
    assert resources[0].description == "New description"


def test_wizard_submit_twice_no_duplicate_speaker_answers(client, cfp_event, cfp_user):
    with scopes_disabled():
        speaker_question = QuestionFactory(
            event=cfp_event,
            question="What is your favourite color?",
            variant=QuestionVariant.STRING,
            target="speaker",
            question_required=QuestionRequired.OPTIONAL,
            position=3,
        )
        sub_type = cfp_event.cfp.default_type_id
        answer_data = {f"question_{speaker_question.pk}": "green"}

    client.force_login(cfp_user)
    for _ in range(2):
        _, info_url = start_wizard(client, cfp_event)
        data = info_data(cfp_event, submission_type=sub_type)
        _, q_url = get_response_and_url(client, info_url, data=data)
        _, profile_url = get_response_and_url(client, q_url, data=answer_data)
        profile_data = {"name": "Jane Doe", "biography": "bio"}
        get_response_and_url(client, profile_url, data=profile_data)

    with scope(event=cfp_event):
        assert cfp_event.submissions.count() == 2
        assert speaker_question.answers.count() == 1


@pytest.mark.parametrize(
    ("first", "second", "state"),
    (
        ("submit", "submit", SubmissionStates.SUBMITTED),
        ("submit", "draft", SubmissionStates.SUBMITTED),
        ("draft", "draft", SubmissionStates.DRAFT),
        ("draft", "submit", SubmissionStates.SUBMITTED),
    ),
)
def test_wizard_repeat_final_post_reuses_submission(
    client, cfp_event, cfp_user, first, second, state
):
    client.force_login(cfp_user)
    session = client.session
    session["pretalx_auth_long_session"] = True
    session.save()
    _, info_url = start_wizard(client, cfp_event)
    _, profile_url = get_response_and_url(client, info_url, data=info_data(cfp_event))
    csrf_token = client.cookies["pretalx_csrftoken"].value
    profile_data = {"name": "Jane Doe", "biography": "bio"}

    get_response_and_url(client, profile_url, data={**profile_data, "action": first})
    _, final_url = get_response_and_url(
        client, profile_url, data={**profile_data, "action": second}
    )

    assert "/me/submissions/" in final_url
    assert client.session["pretalx_auth_long_session"] is True
    assert client.cookies["pretalx_csrftoken"].value == csrf_token
    with scope(event=cfp_event):
        submission = Submission.all_objects.get()
    assert submission.state == state


def test_wizard_anonymous_restart_creates_submission(client, cfp_event):
    with scopes_disabled():
        other = SubmissionFactory(event=cfp_event)

    _, info_url = get_response_and_url(
        client, f"/{cfp_event.slug}/submit/restart-{other.code}/", method="GET"
    )
    _, user_url = get_response_and_url(client, info_url, data=info_data(cfp_event))
    user_data = {
        "register_name": "restart@example.com",
        "register_email": "restart@example.com",
        "register_password": "testpassw0rd!",
        "register_password_repeat": "testpassw0rd!",
    }
    _, profile_url = get_response_and_url(client, user_url, data=user_data)
    get_response_and_url(
        client, profile_url, data={"name": "Jane Doe", "biography": "bio"}
    )

    with scope(event=cfp_event):
        created = Submission.objects.exclude(pk=other.pk).get()
        assert created.speakers.filter(user__email="restart@example.com").exists()


def test_wizard_concurrent_final_post_does_not_create(client, cfp_event, cfp_user):
    client.force_login(cfp_user)
    _, info_url = start_wizard(client, cfp_event)
    _, profile_url = get_response_and_url(client, info_url, data=info_data(cfp_event))
    tmpid = profile_url.strip("/").split("/")[-2]
    cache.add(f"cfp_submit:{client.session.session_key}:{tmpid}", True)

    _, final_url = get_response_and_url(
        client, profile_url, data={"name": "Jane Doe", "biography": "bio"}
    )

    assert "/me/submissions/" in final_url
    with scope(event=cfp_event):
        assert not Submission.all_objects.exists()


def test_wizard_final_post_retry_after_error_creates(
    client, cfp_event, cfp_user, monkeypatch, settings
):
    client.force_login(cfp_user)
    _, info_url = start_wizard(client, cfp_event)
    _, profile_url = get_response_and_url(client, info_url, data=info_data(cfp_event))
    profile_data = {"name": "Jane Doe", "biography": "bio"}

    def explode(**kwargs):
        raise RuntimeError

    monkeypatch.setattr("pretalx.cfp.flow.steps.create_submission", explode)
    settings.DEBUG_PROPAGATE_EXCEPTIONS = False
    client.raise_request_exception = False
    assert client.post(profile_url, data=profile_data).status_code == 500
    monkeypatch.undo()
    _, final_url = get_response_and_url(client, profile_url, data=profile_data)

    assert "/me/submissions/" in final_url
    with scope(event=cfp_event):
        assert Submission.objects.count() == 1


def test_wizard_required_avatar_upload(client, make_image):
    event = EventFactory(
        cfp__deadline=now() + dt.timedelta(days=30),
        cfp__fields={"avatar": {"visibility": "required"}},
    )
    user = UserFactory()
    client.force_login(user)
    _, info_url = start_wizard(client, event)
    data = info_data(event)
    _, profile_url = get_response_and_url(client, info_url, data=data)

    profile_data = {
        "name": "Jane Doe",
        "biography": "bio",
        "avatar_action": "upload",
        "avatar": make_image("avatar.png"),
    }
    _, final_url = get_response_and_url(client, profile_url, data=profile_data)

    assert "/me/submissions/" in final_url
    with scope(event=event):
        assert Submission.objects.count() == 1


def test_wizard_with_required_availabilities(client):
    event = EventFactory(
        cfp__deadline=now() + dt.timedelta(days=30),
        cfp__fields={"availabilities": {"visibility": "required"}},
    )

    _, info_url = start_wizard(client, event)
    data = info_data(event)
    _, user_url = get_response_and_url(client, info_url, data=data)
    user_data = {
        "register_name": "avail@example.com",
        "register_email": "avail@example.com",
        "register_password": "testpassw0rd!",
        "register_password_repeat": "testpassw0rd!",
    }
    _, profile_url = get_response_and_url(client, user_url, data=user_data)

    avail_data = {
        "availabilities": [
            {
                "start": f"{event.date_from}T10:00:00.000Z",
                "end": f"{event.date_from}T18:00:00.000Z",
            }
        ],
        "event": {
            "timezone": str(event.timezone),
            "date_from": str(event.date_from),
            "date_to": str(event.date_to),
        },
    }
    profile_data = {
        "name": "Avail User",
        "biography": "bio",
        "availabilities": json.dumps(avail_data),
    }
    _, final_url = get_response_and_url(client, profile_url, data=profile_data)

    assert final_url == f"/{event.slug}/verify/"
    with scope(event=event):
        assert Submission.objects.count() == 1


def test_wizard_draft_invalid_profile_stays_on_step(client, cfp_event, cfp_user):
    client.force_login(cfp_user)
    _, info_url = start_wizard(client, cfp_event)

    data = info_data(cfp_event, title="Draft Talk")
    _, profile_url = get_response_and_url(client, info_url, data=data)
    assert "/profile/" in profile_url

    profile_data = {"biography": "bio", "action": "draft"}
    _, url = get_response_and_url(client, profile_url, data=profile_data)

    assert "/profile/" in url
    with scope(event=cfp_event):
        assert Submission.all_objects.filter(state=SubmissionStates.DRAFT).count() == 0


def test_wizard_with_resources_required_blocks_without(client):
    event = EventFactory(
        cfp__deadline=now() + dt.timedelta(days=30),
        cfp__fields={"resources": {"visibility": "required"}},
    )
    user = UserFactory()
    client.force_login(user)
    _, info_url = start_wizard(client, event)
    data = info_data(event)
    response, url = get_response_and_url(client, info_url, data=data)

    assert "/info/" in url
    assert list(get_messages(response.wsgi_request)) == []
    assert response.context["resource_formset"].non_form_errors() == [
        "Please add at least one resource."
    ]

    # Providing a resource proceeds past info
    data = info_data(event)
    data.update(
        {
            "resource-TOTAL_FORMS": "1",
            "resource-0-description": "Required resource",
            "resource-0-link": "https://example.com/required",
            "resource-0-is_public": "on",
        }
    )
    _, url = get_response_and_url(client, info_url, data=data)
    assert "/profile/" in url


def test_wizard_resource_link_preserved_on_back_navigation_without_leaks(client):
    event = EventFactory(
        cfp__deadline=now() + dt.timedelta(days=30),
        cfp__fields={"resources": {"visibility": "optional"}},
    )
    with scopes_disabled():
        other_submission = SubmissionFactory(event=event, title="Other talk")
        ResourceFactory(
            submission=other_submission,
            link="https://leak.example.com/secret.pdf",
            description="Slides from other submission",
        )
    user = UserFactory()
    client.force_login(user)
    response, info_url = start_wizard(client, event)
    assert "/info/" in info_url
    content = response.content.decode()
    assert "Slides from other submission" not in content
    assert "https://leak.example.com/secret.pdf" not in content

    data = info_data(event, title="Talk with resource")
    data.update(
        {
            "resource-TOTAL_FORMS": "1",
            "resource-0-description": "My slides",
            "resource-0-link": "https://example.com/slides.pdf",
            "resource-0-is_public": "on",
        }
    )
    _, profile_url = get_response_and_url(client, info_url, data=data)
    assert "/profile/" in profile_url

    # Navigate back
    response, back_url = get_response_and_url(client, info_url, method="GET")
    assert "/info/" in back_url
    content = response.content.decode()
    assert "My slides" in content
    assert "https://example.com/slides.pdf" in content
    assert "https://leak.example.com/secret.pdf" not in content


def test_wizard_blocked_at_submission_limit(client, cfp_event, cfp_user):
    access_code = SubmitterAccessCodeFactory(event=cfp_event)
    speaker = SpeakerFactory(event=cfp_event, user=cfp_user)
    with scopes_disabled():
        cfp_event.cfp.settings["submission_limit"] = 1
        cfp_event.cfp.save()
        SubmissionFactory(event=cfp_event).speakers.add(speaker)
        draft = SubmissionFactory(event=cfp_event, state=SubmissionStates.DRAFT)
        draft.speakers.add(speaker)
    client.force_login(cfp_user)

    response, url = start_wizard(client, cfp_event, access_code=access_code)

    assert "/me/submissions/" in url
    assert [str(m) for m in get_messages(response.wsgi_request)] == [
        "You can submit 1 proposal to this event and have reached that limit."
    ]

    _, url = get_response_and_url(
        client, f"/{cfp_event.slug}/submit/restart-{draft.code}/", method="GET"
    )

    assert "/me/submissions/" in url
    with scope(event=cfp_event):
        draft.refresh_from_db()
    assert draft.state == SubmissionStates.DRAFT


def test_wizard_login_during_wizard_checks_submission_limit(
    client, cfp_event, cfp_user
):
    djmail.outbox = []
    speaker = SpeakerFactory(event=cfp_event, user=cfp_user)
    with scopes_disabled():
        cfp_event.cfp.settings["submission_limit"] = 1
        cfp_event.cfp.save()
        SubmissionFactory(event=cfp_event).speakers.add(speaker)

    _, info_url = start_wizard(client, cfp_event)
    _, user_url = get_response_and_url(
        client, info_url, data=info_data(cfp_event, title="Over the limit")
    )
    _, profile_url = get_response_and_url(
        client,
        user_url,
        data={"login_email": cfp_user.email, "login_password": "testpassw0rd!"},
    )
    response, final_url = get_response_and_url(
        client, profile_url, data={"name": "Jane Doe", "biography": "bio"}
    )

    assert "/me/submissions/" in final_url
    with scope(event=cfp_event):
        saved = Submission.all_objects.get(title="Over the limit")
        assert saved.state == SubmissionStates.DRAFT
        assert list(saved.speakers.values_list("user", flat=True)) == [cfp_user.pk]
    assert djmail.outbox == []
    assert [str(m) for m in get_messages(response.wsgi_request)] == [
        "You can submit 1 proposal to this event and have reached that limit.",
        "Your draft was saved. You can continue to edit it as long as the CfP is open.",
    ]
