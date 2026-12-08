# SPDX-FileCopyrightText: 2023-present Tobias Kunze
# SPDX-License-Identifier: AGPL-3.0-only WITH LicenseRef-Pretalx-AGPL-3.0-Terms

from django.db import transaction
from django.utils.functional import cached_property
from rest_framework import exceptions
from rest_framework.decorators import action

from pretalx.api.documentation import extend_schema
from pretalx.api.serializers.log import ActivityLogSerializer
from pretalx.api.versions import get_api_version_from_request, get_serializer_by_version
from pretalx.event.models import Event
from pretalx.person.rules import is_only_reviewer


class ApiVersionException(exceptions.APIException):
    status_code = 400
    default_detail = "API version not supported."
    default_code = "invalid_version"


class PretalxViewSetMixin:
    endpoint = None
    logtype_map = {
        "create": ".create",
        "update": ".update",
        "partial_update": ".update",
    }

    @cached_property
    def api_version(self):
        try:
            return get_api_version_from_request(self.request)
        except exceptions.APIException as e:
            raise ApiVersionException(detail=e.detail) from None
        except AttributeError:
            raise ApiVersionException from None

    def get_versioned_serializer(self, name):
        try:
            return get_serializer_by_version(name, self.api_version)
        except KeyError:
            raise ApiVersionException from None

    def get_serializer_class(self):
        if hasattr(self, "get_unversioned_serializer_class"):
            base_class = self.get_unversioned_serializer_class()
        else:
            base_class = self.serializer_class
        return self.get_versioned_serializer(base_class.__name__)

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["api_version"] = self.api_version
        locale = self.request.GET.get("lang")
        if self.event and locale and locale in self.event.locales:
            context["override_locale"] = locale
        return context

    @transaction.atomic()
    def perform_create(self, serializer):
        super().perform_create(serializer)
        serializer.instance.log_action(".create", person=self.request.user, orga=True)

    @transaction.atomic()
    def perform_update(self, serializer):
        old_data = serializer.instance.get_instance_data()
        super().perform_update(serializer)
        new_data = serializer.instance.get_instance_data()
        serializer.instance.log_action(
            ".update",
            person=self.request.user,
            orga=True,
            old_data=old_data,
            new_data=new_data,
        )

    @transaction.atomic()
    def perform_destroy(self, instance):
        super().perform_destroy(instance)

    @cached_property
    def event(self):
        # request.event is not present when building API docs
        return getattr(self.request, "event", None)

    def has_perm(self, permission, obj=None):
        model = getattr(self, "model", None) or self.queryset.model
        permission_name = model.get_perm(permission)
        return self.request.user.has_perm(permission_name, obj or self.event)

    @property
    def expanded_fields(self):
        expand_value = self.request.query_params.get("expand", "")
        return [f.strip() for f in expand_value.split(",") if f.strip()]

    def check_expanded_fields(self, *args):
        expand_fields = self.expanded_fields
        return [arg for arg in args if arg in expand_fields]

    def expands_path(self, path):
        return any(
            field == path or field.startswith(f"{path}.")
            for field in self.expanded_fields
        )

    def answer_prefetches(self, path=""):
        expanded = self.expanded_fields
        prefix = f"{path}." if path else ""
        if path and not self.expands_path(path):
            return []
        lookup = prefix.replace(".", "__")
        prefetches = [f"{lookup}options"]
        if any(field.startswith(f"{prefix}question") for field in expanded):
            prefetches += [
                f"{lookup}question__tracks",
                f"{lookup}question__submission_types",
            ]
        return prefetches


class ActivityLogMixin:
    log_permission = Event.get_perm("orga_access")

    @extend_schema(
        summary="Object changelog",
        description="Changelog entries related to this object.",
        responses=ActivityLogSerializer(many=True),
    )
    @action(detail=True, methods=["GET"], url_path="log")
    def log(self, request, **kwargs):
        """Return log entries for this object."""
        if (
            request.user.is_anonymous
            or not request.user.has_perm(self.log_permission, self.event)
            or is_only_reviewer(request.user, self.event)
        ):
            raise exceptions.PermissionDenied
        obj = self.get_object()
        logs = obj.logged_actions().select_related("person", "event")
        page = self.paginate_queryset(logs)
        serializer = ActivityLogSerializer(
            page, many=True, context=self.get_serializer_context()
        )
        return self.get_paginated_response(serializer.data)
