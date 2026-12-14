# SPDX-FileCopyrightText: 2017-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms
#
# This file contains Apache-2.0 licensed contributions copyrighted by the following contributors:
# SPDX-FileContributor: Raphael Michel

import datetime as dt

from django.conf import settings
from django.http import HttpResponseRedirect
from django.views.generic import View

from pretalx.common.views.redirect import get_next_url


class LocaleSet(View):
    def get(self, request, *args, **kwargs):
        url = get_next_url(request, omit_params=["locale"]) or "/"
        resp = HttpResponseRedirect(url)
        locale = request.GET.get("locale")
        if locale in (lc for lc, __ in settings.LANGUAGES):
            if request.user.is_authenticated:
                request.user.locale = locale
                request.user.save(update_fields=["locale"])
                event = getattr(request, "event", None)
                if event and (profile := request.user.get_speaker(event, create=False)):
                    profile.locale = locale
                    profile.save(update_fields=["locale"])

            max_age = dt.timedelta(seconds=10 * 365 * 24 * 60 * 60)
            if hasattr(dt, "UTC"):
                expires = dt.datetime.now(dt.UTC) + max_age
            else:
                expires = dt.datetime.utcnow() + max_age  # noqa: DTZ003  -- fallback for Python 3.10
            resp.set_cookie(
                settings.LANGUAGE_COOKIE_NAME,
                locale,
                max_age=max_age,
                expires=expires.strftime("%a, %d-%b-%Y %H:%M:%S GMT"),
                domain=settings.SESSION_COOKIE_DOMAIN,
            )
        return resp
