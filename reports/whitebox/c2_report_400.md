> [!NOTE]
> Đây là bản báo cáo C2 trung gian trước khi gộp chuẩn hóa (`337/63/2626`). Số liệu chính thức mới nhất (`340 unit có nhánh`, `2636/2636 nhánh = 100.0%`, `60 unit N/A`) nằm tại [README.md](./README.md), [TONG_HOP_HOP_TRANG_400.csv](./TONG_HOP_HOP_TRANG_400.csv) và các hồ sơ unit trong `units/U001..U400/`.

# Báo cáo độ phủ nhánh (C2): 400 unit đầu tiên
- Cách làm: nhóm các unit có trong 1 file vào và tạo bộ test qua 1 file test...py. Ví dụ: nhóm 2 unit is_agenda_visible, event_uses_feedback, tạo bộ test qua file "test_agenda_rules.py"
- Đo C2 cho một function/method:
uv run python reports\WHITE_BOX\measure_unit_branch_coverage.py <đường_dẫn_file_test> <đường_dẫn_file_nguồn> <tên_function>
- Tổng số unit: **400**
- Số unit có nhánh đo được: **337**
- Số unit phủ toàn bộ nhánh đo được: **337**
- Số unit không ghi nhận cung nhánh: **63**
- Số file nguồn chưa được đo: **0**
- Tổng số cung nhánh đo được: **2626/2626 (100.0%)**

> `Không ghi nhận cung nhánh` là N/A, không phải 100%. Chỉ số độ phức tạp Radon CC và cung nhánh của coverage.py là hai phép đo khác nhau; một unit có thể có CC > 1 nhưng coverage.py không ghi nhận cung nhánh trong khoảng dòng của unit đó.

| # | Unit | Vị trí mã nguồn | CC | Nhánh đã phủ | C2 | Kết quả |
| ---: | --- | --- | ---: | ---: | ---: | --- |
| 1 | `event_talk_urls` (hàm) | `src/pretalx/agenda/html_export.py:83-90` | 5 | 6/6 | 100.0% | Đã phủ |
| 2 | `is_agenda_visible` (hàm) | `src/pretalx/agenda/rules.py:39-45` | 4 | — | N/A | Không ghi nhận cung nhánh |
| 3 | `event_uses_feedback` (hàm) | `src/pretalx/agenda/rules.py:88-90` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 4 | `talk_card` (hàm) | `src/pretalx/agenda/views/ascii.py:41-108` | 16 | 18/18 | 100.0% | Đã phủ |
| 5 | `get_line_parts` (hàm) | `src/pretalx/agenda/views/ascii.py:111-124` | 10 | 8/8 | 100.0% | Đã phủ |
| 6 | `draw_dt_line` (hàm) | `src/pretalx/agenda/views/ascii.py:127-182` | 13 | 14/14 | 100.0% | Đã phủ |
| 7 | `draw_grid_for_day` (hàm) | `src/pretalx/agenda/views/ascii.py:185-234` | 19 | 4/4 | 100.0% | Đã phủ |
| 8 | `draw_ascii_schedule` (hàm) | `src/pretalx/agenda/views/ascii.py:249-252` | 2 | 2/2 | 100.0% | Đã phủ |
| 9 | `ScheduleMixin.get_object` (phương thức) | `src/pretalx/agenda/views/schedule.py:59-72` | 4 | 4/4 | 100.0% | Đã phủ |
| 10 | `ScheduleView.get` (phương thức) | `src/pretalx/agenda/views/schedule.py:143-172` | 10 | 10/10 | 100.0% | Đã phủ |
| 11 | `SpeakerView.get_context_data` (phương thức) | `src/pretalx/agenda/views/speaker.py:72-98` | 7 | 6/6 | 100.0% | Đã phủ |
| 12 | `SignupMixin.dispatch` (phương thức) | `src/pretalx/agenda/views/talk.py:319-326` | 2 | 2/2 | 100.0% | Đã phủ |
| 13 | `version_prefix` (hàm) | `src/pretalx/agenda/views/widget.py:65-71` | 3 | 2/2 | 100.0% | Đã phủ |
| 14 | `widget_data` (hàm) | `src/pretalx/agenda/views/widget.py:85-127` | 11 | 12/12 | 100.0% | Đã phủ |
| 15 | `TiebreakerOrderingFilter.get_ordering` (phương thức) | `src/pretalx/api/filters/ordering.py:11-18` | 4 | 2/2 | 100.0% | Đã phủ |
| 16 | `ApiPermission._has_permission` (phương thức) | `src/pretalx/api/permissions.py:29-85` | 19 | 20/20 | 100.0% | Đã phủ |
| 17 | `FeedbackWriteSerializer.__init__` (phương thức) | `src/pretalx/api/serializers/feedback.py:26-30` | 2 | 2/2 | 100.0% | Đã phủ |
| 18 | `MailTemplateSerializer.validate_subject` (phương thức) | `src/pretalx/api/serializers/mail.py:22-25` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 19 | `AnswerSerializer.validate` (phương thức) | `src/pretalx/api/serializers/question.py:274-297` | 9 | 6/6 | 100.0% | Đã phủ |
| 20 | `AnswerCreateSerializer.__init__` (phương thức) | `src/pretalx/api/serializers/question.py:338-352` | 3 | 2/2 | 100.0% | Đã phủ |
| 21 | `TalkSlotOrgaSerializer.validate_description` (phương thức) | `src/pretalx/api/serializers/schedule.py:136-141` | 3 | 2/2 | 100.0% | Đã phủ |
| 22 | `SpeakerSerializer.get_answers` (phương thức) | `src/pretalx/api/serializers/speaker.py:67-79` | 8 | 4/4 | 100.0% | Đã phủ |
| 23 | `SpeakerOrgaSerializer.__init__` (phương thức) | `src/pretalx/api/serializers/speaker.py:115-124` | 6 | 10/10 | 100.0% | Đã phủ |
| 24 | `SubmissionSerializer.get_tags` (phương thức) | `src/pretalx/api/serializers/submission.py:269-277` | 6 | 4/4 | 100.0% | Đã phủ |
| 25 | `SubmissionSerializer.get_resources` (phương thức) | `src/pretalx/api/serializers/submission.py:280-289` | 9 | 4/4 | 100.0% | Đã phủ |
| 26 | `FeedbackViewSet.get_queryset` (phương thức) | `src/pretalx/api/views/feedback.py:72-91` | 6 | 8/8 | 100.0% | Đã phủ |
| 27 | `QuestionViewSet.icon` (phương thức) | `src/pretalx/api/views/question.py:138-146` | 3 | 2/2 | 100.0% | Đã phủ |
| 28 | `AnswerOptionViewSet.get_queryset` (phương thức) | `src/pretalx/api/views/question.py:184-194` | 2 | 2/2 | 100.0% | Đã phủ |
| 29 | `AnswerOptionViewSet.get_unversioned_serializer_class` (phương thức) | `src/pretalx/api/views/question.py:196-199` | 2 | 2/2 | 100.0% | Đã phủ |
| 30 | `AnswerViewSet.perform_create` (phương thức) | `src/pretalx/api/views/question.py:285-322` | 13 | 8/8 | 100.0% | Đã phủ |
| 31 | `ReviewViewSet.get_queryset` (phương thức) | `src/pretalx/api/views/review.py:109-161` | 11 | 12/12 | 100.0% | Đã phủ |
| 32 | `RoomViewSet.get_unversioned_serializer_class` (phương thức) | `src/pretalx/api/views/room.py:62-65` | 3 | 2/2 | 100.0% | Đã phủ |
| 33 | `ScheduleViewSet.release` (phương thức) | `src/pretalx/api/views/schedule.py:174-198` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 34 | `TalkSlotViewSet.get_queryset` (phương thức) | `src/pretalx/api/views/schedule.py:312-379` | 14 | 18/18 | 100.0% | Đã phủ |
| 35 | `SpeakerViewSet.can_change_submissions` (phương thức) | `src/pretalx/api/views/speaker.py:95-97` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 36 | `SpeakerViewSet.get_serializer_context` (phương thức) | `src/pretalx/api/views/speaker.py:117-130` | 2 | 2/2 | 100.0% | Đã phủ |
| 37 | `SubmissionViewSet.get_queryset` (phương thức) | `src/pretalx/api/views/submission.py:258-295` | 8 | 12/12 | 100.0% | Đã phủ |
| 38 | `TeamViewSet.invite` (phương thức) | `src/pretalx/api/views/team.py:107-121` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 39 | `TemplateFlowStep.get_context_data` (phương thức) | `src/pretalx/cfp/flow/base.py:113-126` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 40 | `CfPFlow.__init__` (phương thức) | `src/pretalx/cfp/flow/flow.py:45-65` | 8 | 6/6 | 100.0% | Đã phủ |
| 41 | `CfPFlow.update_field_config` (phương thức) | `src/pretalx/cfp/flow/flow.py:149-168` | 8 | 10/10 | 100.0% | Đã phủ |
| 42 | `InfoStep.get_form_initial` (phương thức) | `src/pretalx/cfp/flow/steps.py:65-75` | 4 | 6/6 | 100.0% | Đã phủ |
| 43 | `InfoStep.done` (phương thức) | `src/pretalx/cfp/flow/steps.py:218-287` | 18 | 24/24 | 100.0% | Đã phủ |
| 44 | `ProfileStep.set_data` (phương thức) | `src/pretalx/cfp/flow/steps.py:427-437` | 5 | 4/4 | 100.0% | Đã phủ |
| 45 | `CfPFormMixin._update_cfp_texts` (phương thức) | `src/pretalx/cfp/forms.py:77-90` | 7 | 6/6 | 100.0% | Đã phủ |
| 46 | `RequestRequire.__init__` (phương thức) | `src/pretalx/cfp/forms.py:103-158` | 13 | 18/18 | 100.0% | Đã phủ |
| 47 | `RequestRequire.get_help_text` (phương thức) | `src/pretalx/cfp/forms.py:161-181` | 6 | 2/2 | 100.0% | Đã phủ |
| 48 | `RequestRequire.validate_field_length` (phương thức) | `src/pretalx/cfp/forms.py:184-195` | 5 | 2/2 | 100.0% | Đã phủ |
| 49 | `RequestRequire.validate_tag_count` (phương thức) | `src/pretalx/cfp/forms.py:218-225` | 6 | 2/2 | 100.0% | Đã phủ |
| 50 | `EventStartpage.access_code` (phương thức) | `src/pretalx/cfp/views/event.py:51-55` | 2 | 2/2 | 100.0% | Đã phủ |
| 51 | `LocaleSet.get` (phương thức) | `src/pretalx/cfp/views/locale.py:17-42` | 8 | 6/6 | 100.0% | Đã phủ |
| 52 | `ProfileView.profile_form` (phương thức) | `src/pretalx/cfp/views/user.py:103-114` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 53 | `ProfileView.post` (phương thức) | `src/pretalx/cfp/views/user.py:141-199` | 12 | 16/16 | 100.0% | Đã phủ |
| 54 | `SubmissionConfirmView.dispatch` (phương thức) | `src/pretalx/cfp/views/user.py:336-343` | 3 | 4/4 | 100.0% | Đã phủ |
| 55 | `SubmissionsEditView.signup_enabled` (phương thức) | `src/pretalx/cfp/views/user.py:499-503` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 56 | `SubmissionsEditView.form_valid` (phương thức) | `src/pretalx/cfp/views/user.py:582-630` | 17 | 10/10 | 100.0% | Đã phủ |
| 57 | `DeleteAccountView.post` (phương thức) | `src/pretalx/cfp/views/user.py:635-642` | 2 | 2/2 | 100.0% | Đã phủ |
| 58 | `SubmitWizard.dispatch` (phương thức) | `src/pretalx/cfp/views/wizard.py:51-112` | 25 | 22/22 | 100.0% | Đã phủ |
| 59 | `SubmitWizard.done` (phương thức) | `src/pretalx/cfp/views/wizard.py:114-161` | 16 | 16/16 | 100.0% | Đã phủ |
| 60 | `check_admin_email` (hàm) | `src/pretalx/common/checks.py:103-115` | 3 | 4/4 | 100.0% | Đã phủ |
| 61 | `check_system_email` (hàm) | `src/pretalx/common/checks.py:119-158` | 11 | 10/10 | 100.0% | Đã phủ |
| 62 | `check_pillow_webp` (hàm) | `src/pretalx/common/checks.py:247-266` | 3 | 2/2 | 100.0% | Đã phủ |
| 63 | `parse_attributes` (hàm) | `src/pretalx/common/components.py:91-113` | 8 | 8/8 | 100.0% | Đã phủ |
| 64 | `generic_event_prefetch` (hàm) | `src/pretalx/common/domain/queries/log.py:14-45` | 9 | 4/4 | 100.0% | Đã phủ |
| 65 | `PretalxCeleryExceptionReporter.get_extra_intro` (phương thức) | `src/pretalx/common/exceptions.py:89-99` | 7 | 8/8 | 100.0% | Đã phủ |
| 66 | `PretalxAdminEmailHandler.emit` (phương thức) | `src/pretalx/common/exceptions.py:110-114` | 3 | 2/2 | 100.0% | Đã phủ |
| 67 | `get_font_definitions` (hàm) | `src/pretalx/common/fonts.py:23-60` | 10 | 14/14 | 100.0% | Đã phủ |
| 68 | `get_font_css` (hàm) | `src/pretalx/common/fonts.py:63-101` | 14 | 16/16 | 100.0% | Đã phủ |
| 69 | `TableExportForm.__init__` (phương thức) | `src/pretalx/common/forms/exports.py:27-104` | 24 | 14/14 | 100.0% | Đã phủ |
| 70 | `TableExportForm._get_columns` (phương thức) | `src/pretalx/common/forms/exports.py:139-161` | 17 | 10/10 | 100.0% | Đã phủ |
| 71 | `TableExportForm._get_ordering` (phương thức) | `src/pretalx/common/forms/exports.py:163-170` | 6 | 4/4 | 100.0% | Đã phủ |
| 72 | `ImageField.validate` (phương thức) | `src/pretalx/common/forms/fields.py:181-185` | 2 | 2/2 | 100.0% | Đã phủ |
| 73 | `CssField.clean` (phương thức) | `src/pretalx/common/forms/fields.py:214-220` | 2 | 2/2 | 100.0% | Đã phủ |
| 74 | `CssField.has_changed` (phương thức) | `src/pretalx/common/forms/fields.py:238-242` | 3 | 2/2 | 100.0% | Đã phủ |
| 75 | `ProfilePictureField.clean` (phương thức) | `src/pretalx/common/forms/fields.py:291-350` | 16 | 22/22 | 100.0% | Đã phủ |
| 76 | `DateTimeField.to_python` (phương thức) | `src/pretalx/common/forms/fields.py:377-386` | 3 | 2/2 | 100.0% | Đã phủ |
| 77 | `AvailabilitiesField._parse_availabilities_json` (phương thức) | `src/pretalx/common/forms/fields.py:574-598` | 4 | 4/4 | 100.0% | Đã phủ |
| 78 | `JsonSubfieldMixin.__init__` (phương thức) | `src/pretalx/common/forms/mixins.py:42-56` | 7 | 10/10 | 100.0% | Đã phủ |
| 79 | `JsonSubfieldMixin._apply_json_subfields` (phương thức) | `src/pretalx/common/forms/mixins.py:58-67` | 4 | 4/4 | 100.0% | Đã phủ |
| 80 | `HierarkeyMixin.save` (phương thức) | `src/pretalx/common/forms/mixins.py:113-147` | 12 | 16/16 | 100.0% | Đã phủ |
| 81 | `TablePreferencesForm.__init__` (phương thức) | `src/pretalx/common/forms/tables.py:25-90` | 21 | 14/14 | 100.0% | Đã phủ |
| 82 | `TablePreferencesForm._is_configurable` (phương thức) | `src/pretalx/common/forms/tables.py:92-99` | 4 | 4/4 | 100.0% | Đã phủ |
| 83 | `add_attribute` (hàm) | `src/pretalx/common/forms/widgets.py:28-33` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 84 | `I18nLabelMixin.id_for_label` (phương thức) | `src/pretalx/common/forms/widgets.py:230-241` | 5 | 2/2 | 100.0% | Đã phủ |
| 85 | `EnhancedSelectMixin.create_option` (phương thức) | `src/pretalx/common/forms/widgets.py:311-328` | 9 | 8/8 | 100.0% | Đã phủ |
| 86 | `ProfilePictureWidget.picture_options` (phương thức) | `src/pretalx/common/forms/widgets.py:700-745` | 12 | 10/10 | 100.0% | Đã phủ |
| 87 | `ProfilePictureWidget.get_context` (phương thức) | `src/pretalx/common/forms/widgets.py:747-786` | 15 | 8/8 | 100.0% | Đã phủ |
| 88 | `_save_image_as_webp` (hàm) | `src/pretalx/common/image.py:76-103` | 2 | 2/2 | 100.0% | Đã phủ |
| 89 | `process_image` (hàm) | `src/pretalx/common/image.py:124-184` | 14 | 18/18 | 100.0% | Đã phủ |
| 90 | `get_thumbnail_field_name` (hàm) | `src/pretalx/common/image.py:187-191` | 2 | 2/2 | 100.0% | Đã phủ |
| 91 | `settings_keys` (hàm) | `src/pretalx/common/log.py:96-106` | 4 | 2/2 | 100.0% | Đã phủ |
| 92 | `settings_snapshot` (hàm) | `src/pretalx/common/log.py:152-174` | 9 | 8/8 | 100.0% | Đã phủ |
| 93 | `resolve_log_changes` (hàm) | `src/pretalx/common/log.py:193-251` | 19 | 28/28 | 100.0% | Đã phủ |
| 94 | `activitylog_object_parts` (hàm) | `src/pretalx/common/log.py:504-560` | 15 | 26/26 | 100.0% | Đã phủ |
| 95 | `Command.build_room` (phương thức) | `src/pretalx/common/management/commands/create_test_event.py:134-143` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 96 | `Command.build_cfp_stage` (phương thức) | `src/pretalx/common/management/commands/create_test_event.py:168-229` | 11 | 2/2 | 100.0% | Đã phủ |
| 97 | `Command.handle` (phương thức) | `src/pretalx/common/management/commands/init.py:56-128` | 10 | 10/10 | 100.0% | Đã phủ |
| 98 | `Command.handle` (phương thức) | `src/pretalx/common/management/commands/shell.py:59-141` | 15 | 20/20 | 100.0% | Đã phủ |
| 99 | `SessionMiddleware.process_response` (phương thức) | `src/pretalx/common/middleware/domains.py:29-69` | 12 | 10/10 | 100.0% | Đã phủ |
| 100 | `EventMiddleware.__call__` (phương thức) | `src/pretalx/common/middleware/event.py:59-112` | 17 | 14/14 | 100.0% | Đã phủ |
| 101 | `EventMiddleware._handle_domain` (phương thức) | `src/pretalx/common/middleware/event.py:186-228` | 11 | 12/12 | 100.0% | Đã phủ |
| 102 | `EventMiddleware._select_locale` (phương thức) | `src/pretalx/common/middleware/event.py:269-294` | 9 | 4/4 | 100.0% | Đã phủ |
| 103 | `get_language_from_query` (hàm) | `src/pretalx/common/middleware/locale.py:22-38` | 8 | 6/6 | 100.0% | Đã phủ |
| 104 | `RejectInvalidInputMiddleware.process_request` (phương thức) | `src/pretalx/common/middleware/security.py:31-52` | 9 | 4/4 | 100.0% | Đã phủ |
| 105 | `SessionValidityMiddleware.__call__` (phương thức) | `src/pretalx/common/middleware/security.py:64-65` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 106 | `SessionValidityMiddleware.login_url` (phương thức) | `src/pretalx/common/middleware/security.py:95-97` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 107 | `TableExport.config` (phương thức) | `src/pretalx/common/models/exports.py:65-72` | 5 | — | N/A | Không ghi nhận cung nhánh |
| 108 | `StaleTolerantGenericForeignKeyDescriptor.__get__` (phương thức) | `src/pretalx/common/models/fields.py:44-54` | 5 | 4/4 | 100.0% | Đã phủ |
| 109 | `CachedFile.session_key_for_request` (phương thức) | `src/pretalx/common/models/file.py:44-46` | 2 | 2/2 | 100.0% | Đã phủ |
| 110 | `ActivityLog.json_data` (phương thức) | `src/pretalx/common/models/log.py:62-64` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 111 | `drop_sensitive_keys` (hàm) | `src/pretalx/common/models/mixins.py:29-36` | 4 | 2/2 | 100.0% | Đã phủ |
| 112 | `LogMixin.log_action` (phương thức) | `src/pretalx/common/models/mixins.py:71-119` | 17 | 20/20 | 100.0% | Đã phủ |
| 113 | `LogMixin.get_instance_data` (phương thức) | `src/pretalx/common/models/mixins.py:128-169` | 12 | 10/10 | 100.0% | Đã phủ |
| 114 | `LogMixin.delete` (phương thức) | `src/pretalx/common/models/mixins.py:181-192` | 6 | 2/2 | 100.0% | Đã phủ |
| 115 | `_score_prefix` (hàm) | `src/pretalx/common/receivers.py:29-33` | 3 | 4/4 | 100.0% | Đã phủ |
| 116 | `_remap_filter` (hàm) | `src/pretalx/common/receivers.py:65-83` | 8 | 12/12 | 100.0% | Đã phủ |
| 117 | `EventPluginSignal._is_active` (phương thức) | `src/pretalx/common/signals.py:40-58` | 10 | 8/8 | 100.0% | Đã phủ |
| 118 | `EventPluginSignal.send` (phương thức) | `src/pretalx/common/signals.py:60-88` | 8 | 10/10 | 100.0% | Đã phủ |
| 119 | `FunctionOrderMixin.__init__` (phương thức) | `src/pretalx/common/tables/columns.py:62-85` | 7 | 12/12 | 100.0% | Đã phủ |
| 120 | `ColourColumn.value` (phương thức) | `src/pretalx/common/tables/columns.py:145-148` | 2 | 2/2 | 100.0% | Đã phủ |
| 121 | `TemplateColumn.render` (phương thức) | `src/pretalx/common/tables/columns.py:174-216` | 7 | 10/10 | 100.0% | Đã phủ |
| 122 | `ActionsColumn._render_button` (phương thức) | `src/pretalx/common/tables/columns.py:330-354` | 7 | 10/10 | 100.0% | Đã phủ |
| 123 | `ActionsColumn.render` (phương thức) | `src/pretalx/common/tables/columns.py:376-418` | 15 | 12/12 | 100.0% | Đã phủ |
| 124 | `QuestionColumn.apply_custom_ordering` (phương thức) | `src/pretalx/common/tables/columns.py:497-507` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 125 | `QuestionColumn.value` (phương thức) | `src/pretalx/common/tables/columns.py:527-557` | 18 | 20/20 | 100.0% | Đã phủ |
| 126 | `TableSerializer.__init__` (phương thức) | `src/pretalx/common/tables/export.py:47-49` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 127 | `CSVSerializer.format_value` (phương thức) | `src/pretalx/common/tables/export.py:136-148` | 8 | 10/10 | 100.0% | Đã phủ |
| 128 | `XLSXSerializer.format_value` (phương thức) | `src/pretalx/common/tables/export.py:226-247` | 12 | 8/8 | 100.0% | Đã phủ |
| 129 | `XLSXSerializer.render` (phương thức) | `src/pretalx/common/tables/export.py:249-331` | 19 | 20/20 | 100.0% | Đã phủ |
| 130 | `filters_to_querydict` (hàm) | `src/pretalx/common/tables/export.py:366-373` | 5 | 4/4 | 100.0% | Đã phủ |
| 131 | `render_export` (hàm) | `src/pretalx/common/tables/export.py:414-421` | 2 | 2/2 | 100.0% | Đã phủ |
| 132 | `TableFilter.field` (phương thức) | `src/pretalx/common/tables/filters.py:125-126` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 133 | `TableFilter.template_name` (phương thức) | `src/pretalx/common/tables/filters.py:133-135` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 134 | `ChoiceFilter._grouped_choices` (phương thức) | `src/pretalx/common/tables/filters.py:311-321` | 7 | 6/6 | 100.0% | Đã phủ |
| 135 | `BooleanFilter.get_pills` (phương thức) | `src/pretalx/common/tables/filters.py:403-404` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 136 | `TableFilterSet.values` (phương thức) | `src/pretalx/common/tables/filters.py:507-522` | 7 | 6/6 | 100.0% | Đã phủ |
| 137 | `TableFilterSet.filtered_count` (phương thức) | `src/pretalx/common/tables/filters.py:602-605` | 2 | 2/2 | 100.0% | Đã phủ |
| 138 | `QuestionColumnMixin._load_all_answers` (phương thức) | `src/pretalx/common/tables/table.py:77-105` | 8 | 4/4 | 100.0% | Đã phủ |
| 139 | `PretalxTable.has_event_permission` (phương thức) | `src/pretalx/common/tables/table.py:163-171` | 8 | 6/6 | 100.0% | Đã phủ |
| 140 | `PretalxTable.export_columns` (phương thức) | `src/pretalx/common/tables/table.py:241-246` | 4 | — | N/A | Không ghi nhận cung nhánh |
| 141 | `PretalxTable.as_values` (phương thức) | `src/pretalx/common/tables/table.py:249-257` | 8 | 2/2 | 100.0% | Đã phủ |
| 142 | `PretalxTable._reflect_data_ordering` (phương thức) | `src/pretalx/common/tables/table.py:277-288` | 5 | 2/2 | 100.0% | Đã phủ |
| 143 | `PretalxTable.order_by` (phương thức) | `src/pretalx/common/tables/table.py:306-335` | 11 | 12/12 | 100.0% | Đã phủ |
| 144 | `PretalxTable.current_ordering` (phương thức) | `src/pretalx/common/tables/table.py:362-371` | 4 | 6/6 | 100.0% | Đã phủ |
| 145 | `PretalxTable._set_columns` (phương thức) | `src/pretalx/common/tables/table.py:385-413` | 11 | 8/8 | 100.0% | Đã phủ |
| 146 | `PretalxTable._validate_ordering` (phương thức) | `src/pretalx/common/tables/table.py:422-433` | 6 | 6/6 | 100.0% | Đã phủ |
| 147 | `PretalxTable._apply_ordering` (phương thức) | `src/pretalx/common/tables/table.py:435-501` | 17 | 22/22 | 100.0% | Đã phủ |
| 148 | `PretalxTable._is_model_field` (phương thức) | `src/pretalx/common/tables/table.py:503-512` | 5 | 2/2 | 100.0% | Đã phủ |
| 149 | `PretalxTable._merge_ordering` (phương thức) | `src/pretalx/common/tables/table.py:518-528` | 11 | 4/4 | 100.0% | Đã phủ |
| 150 | `PretalxTable.configure` (phương thức) | `src/pretalx/common/tables/table.py:530-578` | 11 | 12/12 | 100.0% | Đã phủ |
| 151 | `task_process_image` (hàm) | `src/pretalx/common/tasks.py:18-30` | 5 | 2/2 | 100.0% | Đã phủ |
| 152 | `task_generate_thumbnails` (hàm) | `src/pretalx/common/tasks.py:34-50` | 4 | 4/4 | 100.0% | Đã phủ |
| 153 | `task_cleanup_file` (hàm) | `src/pretalx/common/tasks.py:55-88` | 7 | 8/8 | 100.0% | Đã phủ |
| 154 | `datetimerange` (hàm) | `src/pretalx/common/templatetags/datetimerange.py:49-73` | 7 | 6/6 | 100.0% | Đã phủ |
| 155 | `form_errors` (hàm) | `src/pretalx/common/templatetags/form_errors.py:28-52` | 9 | 6/6 | 100.0% | Đã phủ |
| 156 | `form_media` (hàm) | `src/pretalx/common/templatetags/form_media.py:33-93` | 26 | 32/32 | 100.0% | Đã phủ |
| 157 | `change_row` (hàm) | `src/pretalx/common/templatetags/history.py:64-141` | 25 | 24/24 | 100.0% | Đã phủ |
| 158 | `title_segment` (hàm) | `src/pretalx/common/templatetags/page_title.py:10-13` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 159 | `render_markdown_plaintext` (hàm) | `src/pretalx/common/templatetags/rich_text.py:377-382` | 2 | 2/2 | 100.0% | Đã phủ |
| 160 | `times` (hàm) | `src/pretalx/common/templatetags/times.py:11-20` | 4 | 6/6 | 100.0% | Đã phủ |
| 161 | `generate_script_tag` (hàm) | `src/pretalx/common/templatetags/vite.py:27-33` | 3 | 2/2 | 100.0% | Đã phủ |
| 162 | `log_initial` (hàm) | `src/pretalx/common/text/console.py:91-136` | 12 | 6/6 | 100.0% | Đã phủ |
| 163 | `validate_key` (hàm) | `src/pretalx/common/text/css.py:112-128` | 6 | 8/8 | 100.0% | Đã phủ |
| 164 | `daterange_es` (hàm) | `src/pretalx/common/text/daterange.py:37-59` | 7 | 6/6 | 100.0% | Đã phủ |
| 165 | `detect_markdown` (hàm) | `src/pretalx/common/text/diff.py:32-36` | 4 | 2/2 | 100.0% | Đã phủ |
| 166 | `render_diff` (hàm) | `src/pretalx/common/text/diff.py:88-154` | 20 | 10/10 | 100.0% | Đã phủ |
| 167 | `Button.__init__` (phương thức) | `src/pretalx/common/ui.py:23-54` | 7 | — | N/A | Không ghi nhận cung nhánh |
| 168 | `_channel_luminance` (hàm) | `src/pretalx/common/ui.py:112-113` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 169 | `get_database_info` (hàm) | `src/pretalx/common/update_check.py:35-46` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 170 | `update_check` (hàm) | `src/pretalx/common/update_check.py:65-118` | 12 | 10/10 | 100.0% | Đã phủ |
| 171 | `etag_cache_page` (hàm) | `src/pretalx/common/views/cache.py:87-137` | 17 | 14/14 | 100.0% | Đã phủ |
| 172 | `error_view` (hàm) | `src/pretalx/common/views/errors.py:106-123` | 3 | 4/4 | 100.0% | Đã phủ |
| 173 | `FormLoggingMixin.form_valid` (phương thức) | `src/pretalx/common/views/generic.py:134-168` | 13 | 14/14 | 100.0% | Đã phủ |
| 174 | `CreateOrUpdateView.get_log_action` (phương thức) | `src/pretalx/common/views/generic.py:190-191` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 175 | `CRUDView.get_success_url` (phương thức) | `src/pretalx/common/views/generic.py:455-460` | 4 | 4/4 | 100.0% | Đã phủ |
| 176 | `CRUDView.permission_object` (phương thức) | `src/pretalx/common/views/generic.py:520-523` | 2 | 2/2 | 100.0% | Đã phủ |
| 177 | `CRUDView.get_back_button` (phương thức) | `src/pretalx/common/views/generic.py:540-541` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 178 | `CRUDView.get_url_pattern` (phương thức) | `src/pretalx/common/views/generic.py:629-640` | 8 | — | N/A | Không ghi nhận cung nhánh |
| 179 | `OrgaTableMixin.get_queryset` (phương thức) | `src/pretalx/common/views/generic.py:662-670` | 3 | 2/2 | 100.0% | Đã phủ |
| 180 | `OrgaTableMixin.get_paginate_by` (phương thức) | `src/pretalx/common/views/generic.py:672-685` | 7 | 4/4 | 100.0% | Đã phủ |
| 181 | `OrgaTableMixin._clamp_page_size` (phương thức) | `src/pretalx/common/views/generic.py:688-693` | 2 | 2/2 | 100.0% | Đã phủ |
| 182 | `OrgaTableMixin.get_table_kwargs` (phương thức) | `src/pretalx/common/views/generic.py:704-710` | 2 | 2/2 | 100.0% | Đã phủ |
| 183 | `OrgaTableMixin.get_table_pagination` (phương thức) | `src/pretalx/common/views/generic.py:712-728` | 7 | 6/6 | 100.0% | Đã phủ |
| 184 | `Filterable.filterset` (phương thức) | `src/pretalx/common/views/mixins.py:84-93` | 2 | 2/2 | 100.0% | Đã phủ |
| 185 | `ActionConfirmMixin.action_back_url` (phương thức) | `src/pretalx/common/views/mixins.py:435-441` | 3 | 4/4 | 100.0% | Đã phủ |
| 186 | `ActionConfirmMixin.get_context_data` (phương thức) | `src/pretalx/common/views/mixins.py:449-458` | 3 | 2/2 | 100.0% | Đã phủ |
| 187 | `AsyncFileDownloadMixin.handle_async_download` (phương thức) | `src/pretalx/common/views/mixins.py:548-566` | 7 | 6/6 | 100.0% | Đã phủ |
| 188 | `AsyncFileDownloadMixin._check_task_status` (phương thức) | `src/pretalx/common/views/mixins.py:587-630` | 13 | 14/14 | 100.0% | Đã phủ |
| 189 | `AsyncTaskProgressMixin._check_task_progress` (phương thức) | `src/pretalx/common/views/mixins.py:719-748` | 7 | 10/10 | 100.0% | Đã phủ |
| 190 | `LargeResultSetPaginator.page` (phương thức) | `src/pretalx/common/views/pagination.py:56-63` | 3 | 2/2 | 100.0% | Đã phủ |
| 191 | `_is_samesite_referer` (hàm) | `src/pretalx/common/views/redirect.py:17-28` | 3 | 4/4 | 100.0% | Đã phủ |
| 192 | `shortlink_view` (hàm) | `src/pretalx/common/views/shortlink.py:18-46` | 11 | 18/18 | 100.0% | Đã phủ |
| 193 | `GenericVerifyView.render_result` (phương thức) | `src/pretalx/common/views/verification.py:131-138` | 4 | 2/2 | 100.0% | Đã phủ |
| 194 | `post_create_event` (hàm) | `src/pretalx/event/domain/event.py:54-84` | 8 | 14/14 | 100.0% | Đã phủ |
| 195 | `copy_event_data` (hàm) | `src/pretalx/event/domain/event.py:154-336` | 33 | 40/40 | 100.0% | Đã phủ |
| 196 | `apply_date_edit` (hàm) | `src/pretalx/event/domain/event.py:361-390` | 5 | 6/6 | 100.0% | Đã phủ |
| 197 | `user_teams_in_organiser` (hàm) | `src/pretalx/event/domain/queries/team.py:54-66` | 5 | — | N/A | Không ghi nhận cung nhánh |
| 198 | `EventForm.__init__` (phương thức) | `src/pretalx/event/interfaces/forms/event.py:191-248` | 10 | 8/8 | 100.0% | Đã phủ |
| 199 | `EventForm._init_attendee_signup_fields` (phương thức) | `src/pretalx/event/interfaces/forms/event.py:250-266` | 2 | 2/2 | 100.0% | Đã phủ |
| 200 | `BaseEventExtraLinkFormSet.save_new` (phương thức) | `src/pretalx/event/interfaces/forms/event.py:429-434` | 2 | 2/2 | 100.0% | Đã phủ |
| 201 | `EventWizardOrganiserForm.submitted_organiser` (phương thức) | `src/pretalx/event/interfaces/forms/event.py:504-512` | 3 | 2/2 | 100.0% | Đã phủ |
| 202 | `EventWizardPluginForm.__init__` (phương thức) | `src/pretalx/event/interfaces/forms/event.py:701-734` | 8 | 6/6 | 100.0% | Đã phủ |
| 203 | `Event.clean` (phương thức) | `src/pretalx/event/models/event.py:465-478` | 9 | 6/6 | 100.0% | Đã phủ |
| 204 | `can_change_any_organiser_settings` (hàm) | `src/pretalx/event/rules.py:67-69` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 205 | `validate_attendee_signup_settings` (hàm) | `src/pretalx/event/validators/event.py:26-39` | 6 | 8/8 | 100.0% | Đã phủ |
| 206 | `custom_domain_points_to_site` (hàm) | `src/pretalx/event/validators/event.py:114-146` | 7 | 6/6 | 100.0% | Đã phủ |
| 207 | `check_access_permissions` (hàm) | `src/pretalx/event/validators/organiser.py:9-74` | 19 | 14/14 | 100.0% | Đã phủ |
| 208 | `build_session_mail_task_data` (hàm) | `src/pretalx/mail/domain/compose.py:37-50` | 4 | 6/6 | 100.0% | Đã phủ |
| 209 | `MailContext.render_placeholder` (phương thức) | `src/pretalx/mail/domain/context.py:54-67` | 4 | 2/2 | 100.0% | Đã phủ |
| 210 | `get_mail_context` (hàm) | `src/pretalx/mail/domain/context.py:85-121` | 20 | 14/14 | 100.0% | Đã phủ |
| 211 | `_validate_safe_extra_context` (hàm) | `src/pretalx/mail/domain/context.py:124-136` | 4 | 6/6 | 100.0% | Đã phủ |
| 212 | `TrustedPlainMailTextPlaceholder.render` (phương thức) | `src/pretalx/mail/domain/placeholders.py:165-166` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 213 | `BaseRichMailTextPlaceholder.explanation` (phương thức) | `src/pretalx/mail/domain/placeholders.py:196-197` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 214 | `get_used_placeholders` (hàm) | `src/pretalx/mail/domain/placeholders.py:372-384` | 8 | 10/10 | 100.0% | Đã phủ |
| 215 | `_scan_markdown_state` (hàm) | `src/pretalx/mail/domain/preview.py:27-41` | 11 | 16/16 | 100.0% | Đã phủ |
| 216 | `save_draft` (hàm) | `src/pretalx/mail/domain/queue.py:25-59` | 12 | 16/16 | 100.0% | Đã phủ |
| 217 | `bulk_create_drafts` (hàm) | `src/pretalx/mail/domain/queue.py:62-151` | 24 | 20/20 | 100.0% | Đã phủ |
| 218 | `assert_rendered` (hàm) | `src/pretalx/mail/domain/render.py:24-41` | 6 | 6/6 | 100.0% | Đã phủ |
| 219 | `render_to_mail` (hàm) | `src/pretalx/mail/domain/render.py:61-101` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 220 | `render_template_to_mail` (hàm) | `src/pretalx/mail/domain/render.py:119-148` | 2 | 2/2 | 100.0% | Đã phủ |
| 221 | `send_draft` (hàm) | `src/pretalx/mail/domain/send.py:53-108` | 11 | 12/12 | 100.0% | Đã phủ |
| 222 | `mail_backend_for_event` (hàm) | `src/pretalx/mail/domain/smtp.py:39-57` | 4 | 2/2 | 100.0% | Đã phủ |
| 223 | `filter_recipients` (hàm) | `src/pretalx/mail/domain/smtp.py:79-99` | 9 | 4/4 | 100.0% | Đã phủ |
| 224 | `resolve_envelope` (hàm) | `src/pretalx/mail/domain/smtp.py:102-127` | 12 | 8/8 | 100.0% | Đã phủ |
| 225 | `deliver_payload` (hàm) | `src/pretalx/mail/domain/smtp.py:202-238` | 2 | 2/2 | 100.0% | Đã phủ |
| 226 | `WriteSessionMailForm.clean` (phương thức) | `src/pretalx/mail/interfaces/forms/compose.py:169-248` | 24 | 24/24 | 100.0% | Đã phủ |
| 227 | `MailSettingsForm.__init__` (phương thức) | `src/pretalx/mail/interfaces/forms/config.py:86-90` | 3 | 2/2 | 100.0% | Đã phủ |
| 228 | `MailSettingsForm.clean` (phương thức) | `src/pretalx/mail/interfaces/forms/config.py:92-142` | 12 | 12/12 | 100.0% | Đã phủ |
| 229 | `MailDetailForm.save` (phương thức) | `src/pretalx/mail/interfaces/forms/queued_mail.py:48-76` | 11 | 8/8 | 100.0% | Đã phủ |
| 230 | `MailTemplateForm.__init__` (phương thức) | `src/pretalx/mail/interfaces/forms/template.py:19-29` | 4 | 4/4 | 100.0% | Đã phủ |
| 231 | `expire_stale_mails_periodic` (hàm) | `src/pretalx/mail/receivers.py:15-20` | 2 | 2/2 | 100.0% | Đã phủ |
| 232 | `task_create_mails_for_template` (hàm) | `src/pretalx/mail/tasks.py:148-176` | 4 | 4/4 | 100.0% | Đã phủ |
| 233 | `task_send_outbox_mails` (hàm) | `src/pretalx/mail/tasks.py:181-198` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 234 | `orga_events` (hàm) | `src/pretalx/orga/context_processors.py:23-82` | 17 | 12/12 | 100.0% | Đã phủ |
| 235 | `ReviewAssignmentForm.__init__` (phương thức) | `src/pretalx/orga/forms/review.py:36-70` | 7 | 6/6 | 100.0% | Đã phủ |
| 236 | `ReviewAssignImportForm.clean_import_file` (phương thức) | `src/pretalx/orga/forms/review.py:243-249` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 237 | `RemoveSpeakerForm.__init__` (phương thức) | `src/pretalx/orga/forms/submission.py:45-48` | 2 | 2/2 | 100.0% | Đã phủ |
| 238 | `AddSpeakerForm.__init__` (phương thức) | `src/pretalx/orga/forms/submission.py:96-133` | 7 | 6/6 | 100.0% | Đã phủ |
| 239 | `AddSpeakerForm._render_invite` (phương thức) | `src/pretalx/orga/forms/submission.py:135-151` | 2 | 2/2 | 100.0% | Đã phủ |
| 240 | `AddSpeakerForm._resolve_speaker` (phương thức) | `src/pretalx/orga/forms/submission.py:241-256` | 7 | 4/4 | 100.0% | Đã phủ |
| 241 | `add_html_below_session_pages` (hàm) | `src/pretalx/orga/receivers.py:37-45` | 2 | 2/2 | 100.0% | Đã phủ |
| 242 | `can_view_speaker_names` (hàm) | `src/pretalx/orga/rules.py:8-17` | 5 | 2/2 | 100.0% | Đã phủ |
| 243 | `SubmitterAccessCodeTable.render_maximum_uses` (phương thức) | `src/pretalx/orga/tables/cfp.py:77-78` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 244 | `SubmitterAccessCodeTable.value_submission_types` (phương thức) | `src/pretalx/orga/tables/cfp.py:83-85` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 245 | `TrackTable.__init__` (phương thức) | `src/pretalx/orga/tables/cfp.py:181-185` | 2 | 2/2 | 100.0% | Đã phủ |
| 246 | `SpeakerInformationTable.__init__` (phương thức) | `src/pretalx/orga/tables/speaker.py:63-67` | 2 | 2/2 | 100.0% | Đã phủ |
| 247 | `SpeakerTable.value_has_arrived` (phương thức) | `src/pretalx/orga/tables/speaker.py:285-288` | 2 | 2/2 | 100.0% | Đã phủ |
| 248 | `SpeakerTable.render_speaker_type` (phương thức) | `src/pretalx/orga/tables/speaker.py:318-321` | 2 | 2/2 | 100.0% | Đã phủ |
| 249 | `SubmissionValuesMixin._anonymisable` (phương thức) | `src/pretalx/orga/tables/submission.py:131-134` | 3 | 2/2 | 100.0% | Đã phủ |
| 250 | `SubmissionValuesMixin.get_filter_options` (phương thức) | `src/pretalx/orga/tables/submission.py:178-183` | 4 | 2/2 | 100.0% | Đã phủ |
| 251 | `ReviewTable._raw_score` (phương thức) | `src/pretalx/orga/tables/submission.py:506-507` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 252 | `ReviewTable.__init__` (phương thức) | `src/pretalx/orga/tables/submission.py:606-709` | 27 | 26/26 | 100.0% | Đã phủ |
| 253 | `ReviewTable.get_can_see_all_reviews` (phương thức) | `src/pretalx/orga/tables/submission.py:712-715` | 4 | 2/2 | 100.0% | Đã phủ |
| 254 | `ReviewTable._load_all_scores` (phương thức) | `src/pretalx/orga/tables/submission.py:770-816` | 17 | 16/16 | 100.0% | Đã phủ |
| 255 | `TestMailView.post` (phương thức) | `src/pretalx/orga/views/admin.py:69-106` | 3 | 2/2 | 100.0% | Đã phủ |
| 256 | `VerifyView.get_success_url` (phương thức) | `src/pretalx/orga/views/auth.py:83-87` | 3 | 2/2 | 100.0% | Đã phủ |
| 257 | `RecoverView.dispatch` (phương thức) | `src/pretalx/orga/views/auth.py:126-131` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 258 | `CfPTextDetail.form_valid` (phương thức) | `src/pretalx/orga/views/cfp.py:158-179` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 259 | `QuestionView.target_tables` (phương thức) | `src/pretalx/orga/views/cfp.py:250-251` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 260 | `QuestionView.order_handler` (phương thức) | `src/pretalx/orga/views/cfp.py:261-277` | 5 | 8/8 | 100.0% | Đã phủ |
| 261 | `QuestionView.get_generic_title` (phương thức) | `src/pretalx/orga/views/cfp.py:279-287` | 3 | 4/4 | 100.0% | Đã phủ |
| 262 | `QuestionView.base_search_url` (phương thức) | `src/pretalx/orga/views/cfp.py:362-381` | 11 | 12/12 | 100.0% | Đã phủ |
| 263 | `QuestionView.get_context_data` (phương thức) | `src/pretalx/orga/views/cfp.py:383-413` | 7 | 10/10 | 100.0% | Đã phủ |
| 264 | `QuestionView.form_valid` (phương thức) | `src/pretalx/orga/views/cfp.py:415-462` | 13 | 14/14 | 100.0% | Đã phủ |
| 265 | `AccessCodeView.get_context_data` (phương thức) | `src/pretalx/orga/views/cfp.py:766-774` | 2 | 2/2 | 100.0% | Đã phủ |
| 266 | `get_field_label` (hàm) | `src/pretalx/orga/views/cfp.py:839-847` | 4 | 2/2 | 100.0% | Đã phủ |
| 267 | `CfPEditorMixin._get_ordered_field_keys` (phương thức) | `src/pretalx/orga/views/cfp.py:961-973` | 8 | 8/8 | 100.0% | Đã phủ |
| 268 | `CfPEditorMixin._build_field_data` (phương thức) | `src/pretalx/orga/views/cfp.py:975-1025` | 16 | 14/14 | 100.0% | Đã phủ |
| 269 | `EventDashboardView.get_attention_items` (phương thức) | `src/pretalx/orga/views/dashboard.py:205-297` | 14 | 16/16 | 100.0% | Đã phủ |
| 270 | `EventDashboardView.get_context_data` (phương thức) | `src/pretalx/orga/views/dashboard.py:314-466` | 13 | 12/12 | 100.0% | Đã phủ |
| 271 | `EventLive.post` (phương thức) | `src/pretalx/orga/views/event.py:229-253` | 7 | 8/8 | 100.0% | Đã phủ |
| 272 | `EventReviewSettings.scores_formset` (phương thức) | `src/pretalx/orga/views/event.py:423-438` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 273 | `TableExportView.get_queryset` (phương thức) | `src/pretalx/orga/views/exports.py:58-64` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 274 | `TableExportView.table_picker_form` (phương thức) | `src/pretalx/orga/views/exports.py:91-94` | 2 | 2/2 | 100.0% | Đã phủ |
| 275 | `ExportDownloadMixin.get_async_download_filename` (phương thức) | `src/pretalx/orga/views/exports.py:205-209` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 276 | `HtmlExportDownloadView.get` (phương thức) | `src/pretalx/orga/views/exports.py:368-376` | 6 | 6/6 | 100.0% | Đã phủ |
| 277 | `MailDetail.form_valid` (phương thức) | `src/pretalx/orga/views/mails.py:329-348` | 4 | 6/6 | 100.0% | Đã phủ |
| 278 | `TeamMemberDelete.post` (phương thức) | `src/pretalx/orga/views/organiser.py:289-304` | 3 | 2/2 | 100.0% | Đã phủ |
| 279 | `OrganiserDetail.get_context_data` (phương thức) | `src/pretalx/orga/views/organiser.py:336-343` | 3 | 2/2 | 100.0% | Đã phủ |
| 280 | `UserSettings.post` (phương thức) | `src/pretalx/orga/views/person.py:81-128` | 14 | 18/18 | 100.0% | Đã phủ |
| 281 | `PreferencesView.post` (phương thức) | `src/pretalx/orga/views/person.py:185-235` | 10 | 14/14 | 100.0% | Đã phủ |
| 282 | `ReviewDashboard.can_accept_submissions` (phương thức) | `src/pretalx/orga/views/review.py:102-106` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 283 | `ReviewDashboard.post` (phương thức) | `src/pretalx/orga/views/review.py:143-212` | 14 | 18/18 | 100.0% | Đã phủ |
| 284 | `BulkReview._build_row` (phương thức) | `src/pretalx/orga/views/review.py:300-307` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 285 | `BulkReview.post` (phương thức) | `src/pretalx/orga/views/review.py:342-374` | 7 | 12/12 | 100.0% | Đã phủ |
| 286 | `BulkTagging.post` (phương thức) | `src/pretalx/orga/views/review.py:409-450` | 11 | 14/14 | 100.0% | Đã phủ |
| 287 | `ReviewSubmission.qform` (phương thức) | `src/pretalx/orga/views/review.py:622-630` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 288 | `ReviewSubmission.form_valid` (phương thức) | `src/pretalx/orga/views/review.py:679-691` | 5 | 6/6 | 100.0% | Đã phủ |
| 289 | `ReviewSubmission.post` (phương thức) | `src/pretalx/orga/views/review.py:693-706` | 5 | 4/4 | 100.0% | Đã phủ |
| 290 | `ReviewAssignment.form_type` (phương thức) | `src/pretalx/orga/views/review.py:823-827` | 3 | 2/2 | 100.0% | Đã phủ |
| 291 | `serialize_slot` (hàm) | `src/pretalx/orga/views/schedule.py:243-277` | 9 | 2/2 | 100.0% | Đã phủ |
| 292 | `TalkList.post` (phương thức) | `src/pretalx/orga/views/schedule.py:311-338` | 7 | 4/4 | 100.0% | Đã phủ |
| 293 | `ScheduleAvailabilities.get` (phương thức) | `src/pretalx/orga/views/schedule.py:358-371` | 5 | — | N/A | Không ghi nhận cung nhánh |
| 294 | `TalkUpdate.patch` (phương thức) | `src/pretalx/orga/views/schedule.py:385-415` | 8 | 8/8 | 100.0% | Đã phủ |
| 295 | `RoomHide.perform_action` (phương thức) | `src/pretalx/orga/views/schedule.py:550-558` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 296 | `SpeakerCreate.form_valid` (phương thức) | `src/pretalx/orga/views/speaker.py:81-91` | 3 | 2/2 | 100.0% | Đã phủ |
| 297 | `SpeakerDetail.mails` (phương thức) | `src/pretalx/orga/views/speaker.py:162-169` | 2 | 2/2 | 100.0% | Đã phủ |
| 298 | `SpeakerInvite.get_object` (phương thức) | `src/pretalx/orga/views/speaker.py:276-280` | 2 | 2/2 | 100.0% | Đã phủ |
| 299 | `SubmissionDelete.action_object_name` (phương thức) | `src/pretalx/orga/views/submission.py:331-334` | 2 | 2/2 | 100.0% | Đã phủ |
| 300 | `SubmissionDelete.action_text` (phương thức) | `src/pretalx/orga/views/submission.py:337-346` | 3 | 2/2 | 100.0% | Đã phủ |
| 301 | `SubmissionSpeakersReorder.post` (phương thức) | `src/pretalx/orga/views/submission.py:421-431` | 3 | 2/2 | 100.0% | Đã phủ |
| 302 | `SubmissionContent._formset` (phương thức) | `src/pretalx/orga/views/submission.py:576-595` | 5 | 2/2 | 100.0% | Đã phủ |
| 303 | `SubmissionContent.form_valid` (phương thức) | `src/pretalx/orga/views/submission.py:675-746` | 26 | 22/22 | 100.0% | Đã phủ |
| 304 | `Anonymise.form_valid` (phương thức) | `src/pretalx/orga/views/submission.py:888-897` | 4 | 4/4 | 100.0% | Đã phủ |
| 305 | `nav_typeahead` (hàm) | `src/pretalx/orga/views/typeahead.py:84-224` | 22 | 20/20 | 100.0% | Đã phủ |
| 306 | `create_speaker_profile` (hàm) | `src/pretalx/person/domain/profile.py:21-41` | 6 | 2/2 | 100.0% | Đã phủ |
| 307 | `merge_speaker_profiles` (hàm) | `src/pretalx/person/domain/profile.py:172-244` | 20 | 28/28 | 100.0% | Đã phủ |
| 308 | `shred_user` (hàm) | `src/pretalx/person/domain/user.py:105-131` | 6 | 4/4 | 100.0% | Đã phủ |
| 309 | `set_verification_state` (hàm) | `src/pretalx/person/domain/verification.py:304-320` | 3 | 4/4 | 100.0% | Đã phủ |
| 310 | `get_client_ip` (hàm) | `src/pretalx/person/interfaces/forms/auth.py:41-58` | 6 | 6/6 | 100.0% | Đã phủ |
| 311 | `SpeakerLoginInfoForm.clean` (phương thức) | `src/pretalx/person/interfaces/forms/auth.py:185-200` | 5 | 2/2 | 100.0% | Đã phủ |
| 312 | `UserForm.__init__` (phương thức) | `src/pretalx/person/interfaces/forms/auth.py:281-303` | 2 | 2/2 | 100.0% | Đã phủ |
| 313 | `UserForm._increment_rate_limit` (phương thức) | `src/pretalx/person/interfaces/forms/auth.py:348-353` | 3 | 2/2 | 100.0% | Đã phủ |
| 314 | `UserForm._clean_register` (phương thức) | `src/pretalx/person/interfaces/forms/auth.py:377-397` | 3 | 2/2 | 100.0% | Đã phủ |
| 315 | `SpeakerProfileForm.__init__` (phương thức) | `src/pretalx/person/interfaces/forms/profile.py:31-150` | 38 | 30/30 | 100.0% | Đã phủ |
| 316 | `SpeakerProfileForm.clean_locale` (phương thức) | `src/pretalx/person/interfaces/forms/profile.py:155-156` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 317 | `SpeakerAvailabilityForm.save` (phương thức) | `src/pretalx/person/interfaces/forms/profile.py:200-209` | 3 | 2/2 | 100.0% | Đã phủ |
| 318 | `SpeakerMergeForm.__init__` (phương thức) | `src/pretalx/person/interfaces/forms/profile.py:250-315` | 17 | 12/12 | 100.0% | Đã phủ |
| 319 | `ProfilePictureMixin.avatar_url` (phương thức) | `src/pretalx/person/models/picture.py:42-50` | 2 | 2/2 | 100.0% | Đã phủ |
| 320 | `UserEventPreferences._retrieve_parent` (phương thức) | `src/pretalx/person/models/preferences.py:46-71` | 7 | 10/10 | 100.0% | Đã phủ |
| 321 | `validate_username` (hàm) | `src/pretalx/person/models/user.py:63-69` | 2 | 2/2 | 100.0% | Đã phủ |
| 322 | `User.get_initials` (phương thức) | `src/pretalx/person/models/user.py:204-205` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 323 | `User.get_permissions_for_event` (phương thức) | `src/pretalx/person/models/user.py:334-371` | 12 | 10/10 | 100.0% | Đã phủ |
| 324 | `is_only_reviewer` (hàm) | `src/pretalx/person/rules.py:29-35` | 4 | 2/2 | 100.0% | Đã phủ |
| 325 | `is_deletable_speaker_profile` (hàm) | `src/pretalx/person/rules.py:45-55` | 4 | 6/6 | 100.0% | Đã phủ |
| 326 | `merged_speaker_availabilities` (hàm) | `src/pretalx/schedule/domain/availability.py:24-53` | 7 | 8/8 | 100.0% | Đã phủ |
| 327 | `build_changelog` (hàm) | `src/pretalx/schedule/domain/changelog.py:11-62` | 15 | 12/12 | 100.0% | Đã phủ |
| 328 | `_serialize_changes` (hàm) | `src/pretalx/schedule/domain/changes.py:16-60` | 12 | 6/6 | 100.0% | Đã phủ |
| 329 | `_deserialize_changes` (hàm) | `src/pretalx/schedule/domain/changes.py:63-163` | 28 | 40/40 | 100.0% | Đã phủ |
| 330 | `calculate_schedule_changes` (hàm) | `src/pretalx/schedule/domain/changes.py:166-243` | 14 | 18/18 | 100.0% | Đã phủ |
| 331 | `_handle_submission_move` (hàm) | `src/pretalx/schedule/domain/changes.py:246-286` | 14 | 6/6 | 100.0% | Đã phủ |
| 332 | `build_slot_vevent` (hàm) | `src/pretalx/schedule/domain/ical.py:25-51` | 7 | — | N/A | Không ghi nhận cung nhánh |
| 333 | `get_full_notifications` (hàm) | `src/pretalx/schedule/domain/notifications.py:37-47` | 3 | 2/2 | 100.0% | Đã phủ |
| 334 | `active_schedule_pks` (hàm) | `src/pretalx/schedule/domain/room.py:35-39` | 2 | 2/2 | 100.0% | Đã phủ |
| 335 | `get_talk_warnings` (hàm) | `src/pretalx/schedule/domain/warnings.py:20-135` | 18 | 22/22 | 100.0% | Đã phủ |
| 336 | `_signup_capacity_warnings` (hàm) | `src/pretalx/schedule/domain/warnings.py:138-166` | 8 | 8/8 | 100.0% | Đã phủ |
| 337 | `get_all_talk_warnings` (hàm) | `src/pretalx/schedule/domain/warnings.py:171-236` | 11 | 12/12 | 100.0% | Đã phủ |
| 338 | `_overlapping_pks` (hàm) | `src/pretalx/schedule/domain/warnings.py:239-261` | 12 | 18/18 | 100.0% | Đã phủ |
| 339 | `ScheduleData.data` (phương thức) | `src/pretalx/schedule/interfaces/exporters.py:65-147` | 23 | 22/22 | 100.0% | Đã phủ |
| 340 | `FrabJsonExporter._get_data` (phương thức) | `src/pretalx/schedule/interfaces/exporters.py:199-310` | 16 | — | N/A | Không ghi nhận cung nhánh |
| 341 | `build_widget_data` (hàm) | `src/pretalx/schedule/interfaces/widget.py:9-145` | 29 | 20/20 | 100.0% | Đã phủ |
| 342 | `Availability.union` (phương thức) | `src/pretalx/schedule/models/availability.py:144-161` | 4 | 6/6 | 100.0% | Đã phủ |
| 343 | `Schedule.previous_schedule` (phương thức) | `src/pretalx/schedule/models/schedule.py:114-118` | 2 | 2/2 | 100.0% | Đã phủ |
| 344 | `TalkSlot.clean` (phương thức) | `src/pretalx/schedule/models/slot.py:138-154` | 7 | 6/6 | 100.0% | Đã phủ |
| 345 | `TalkSlot.event` (phương thức) | `src/pretalx/schedule/models/slot.py:157-158` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 346 | `TalkSlot.signup_status` (phương thức) | `src/pretalx/schedule/models/slot.py:201-206` | 3 | 4/4 | 100.0% | Đã phủ |
| 347 | `TalkSlot.frab_slug` (phương thức) | `src/pretalx/schedule/models/slot.py:233-241` | 2 | 2/2 | 100.0% | Đã phủ |
| 348 | `validate_slot_within_event` (hàm) | `src/pretalx/schedule/validators/slot.py:8-14` | 7 | 6/6 | 100.0% | Đã phủ |
| 349 | `redeem_access_code` (hàm) | `src/pretalx/submission/domain/access_code.py:24-36` | 3 | 2/2 | 100.0% | Đã phủ |
| 350 | `questions_for_user` (hàm) | `src/pretalx/submission/domain/queries/question.py:53-90` | 10 | 12/12 | 100.0% | Đã phủ |
| 351 | `missing_questions_for_speaker` (hàm) | `src/pretalx/submission/domain/queries/question.py:137-182` | 19 | 16/16 | 100.0% | Đã phủ |
| 352 | `search_submissions` (hàm) | `src/pretalx/submission/domain/queries/submission.py:91-115` | 5 | 8/8 | 100.0% | Đã phủ |
| 353 | `talks_for_event` (hàm) | `src/pretalx/submission/domain/queries/submission.py:178-185` | 2 | 2/2 | 100.0% | Đã phủ |
| 354 | `submission_state_facets` (hàm) | `src/pretalx/submission/domain/queries/submission.py:196-215` | 3 | 2/2 | 100.0% | Đã phủ |
| 355 | `apply_uploaded_options` (hàm) | `src/pretalx/submission/domain/question.py:42-90` | 14 | 18/18 | 100.0% | Đã phủ |
| 356 | `recalculate_event_scores` (hàm) | `src/pretalx/submission/domain/review.py:47-51` | 2 | 2/2 | 100.0% | Đã phủ |
| 357 | `update_review_phase` (hàm) | `src/pretalx/submission/domain/review.py:94-112` | 6 | 6/6 | 100.0% | Đã phủ |
| 358 | `create_submission` (hàm) | `src/pretalx/submission/domain/submission.py:36-103` | 13 | 18/18 | 100.0% | Đã phủ |
| 359 | `set_submission_state` (hàm) | `src/pretalx/submission/domain/submission.py:190-264` | 15 | 14/14 | 100.0% | Đã phủ |
| 360 | `set_pending_state` (hàm) | `src/pretalx/submission/domain/submission.py:407-419` | 4 | 4/4 | 100.0% | Đã phủ |
| 361 | `reorder_speakers` (hàm) | `src/pretalx/submission/domain/submission.py:526-549` | 8 | 6/6 | 100.0% | Đã phủ |
| 362 | `available_submission_types_for_submitter` (hàm) | `src/pretalx/submission/domain/submission.py:685-724` | 12 | 10/10 | 100.0% | Đã phủ |
| 363 | `propagate_default_duration` (hàm) | `src/pretalx/submission/domain/submission_type.py:9-13` | 2 | 2/2 | 100.0% | Đã phủ |
| 364 | `SubmissionCard.draw` (phương thức) | `src/pretalx/submission/interfaces/cards.py:107-161` | 4 | 4/4 | 100.0% | Đã phủ |
| 365 | `_resolve_fonts` (hàm) | `src/pretalx/submission/interfaces/cards.py:165-201` | 10 | 14/14 | 100.0% | Đã phủ |
| 366 | `QuestionAnswerFilter.filter` (phương thức) | `src/pretalx/submission/interfaces/filters.py:120-136` | 9 | 8/8 | 100.0% | Đã phủ |
| 367 | `question_scope_filters` (hàm) | `src/pretalx/submission/interfaces/filters.py:261-285` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 368 | `ResourcesFilter.filter` (phương thức) | `src/pretalx/submission/interfaces/filters.py:392-396` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 369 | `_locale_choices` (hàm) | `src/pretalx/submission/interfaces/filters.py:406-410` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 370 | `SubmitterAccessCodeForm.__init__` (phương thức) | `src/pretalx/submission/interfaces/forms/access_code.py:17-30` | 3 | 4/4 | 100.0% | Đã phủ |
| 371 | `_build_boolean` (hàm) | `src/pretalx/submission/interfaces/forms/question.py:70-77` | 3 | — | N/A | Không ghi nhận cung nhánh |
| 372 | `_build_datetime` (hàm) | `src/pretalx/submission/interfaces/forms/question.py:193-210` | 4 | 4/4 | 100.0% | Đã phủ |
| 373 | `QuestionsForm.save` (phương thức) | `src/pretalx/submission/interfaces/forms/question.py:361-388` | 6 | 4/4 | 100.0% | Đã phủ |
| 374 | `QuestionOrgaForm.clean_options` (phương thức) | `src/pretalx/submission/interfaces/forms/question.py:463-482` | 10 | 2/2 | 100.0% | Đã phủ |
| 375 | `QuestionOrgaForm._get_pending_option_count` (phương thức) | `src/pretalx/submission/interfaces/forms/question.py:484-495` | 9 | 6/6 | 100.0% | Đã phủ |
| 376 | `ReviewScoreCategoryForm.clean` (phương thức) | `src/pretalx/submission/interfaces/forms/review.py:196-219` | 12 | 6/6 | 100.0% | Đã phủ |
| 377 | `ReviewScoreCategoryForm.save` (phương thức) | `src/pretalx/submission/interfaces/forms/review.py:221-239` | 9 | 10/10 | 100.0% | Đã phủ |
| 378 | `ReviewForm.clean` (phương thức) | `src/pretalx/submission/interfaces/forms/review.py:328-345` | 5 | 6/6 | 100.0% | Đã phủ |
| 379 | `SubmissionInfoForm._prefill_initial` (phương thức) | `src/pretalx/submission/interfaces/forms/submission.py:78-94` | 10 | 6/6 | 100.0% | Đã phủ |
| 380 | `SubmissionInfoForm._configure_submission_types` (phương thức) | `src/pretalx/submission/interfaces/forms/submission.py:139-156` | 6 | 6/6 | 100.0% | Đã phủ |
| 381 | `InfoForm.clean_additional_speaker` (phương thức) | `src/pretalx/submission/interfaces/forms/submission.py:284-308` | 7 | 6/6 | 100.0% | Đã phủ |
| 382 | `SubmissionOrgaForm.__init__` (phương thức) | `src/pretalx/submission/interfaces/forms/submission.py:320-417` | 30 | 34/34 | 100.0% | Đã phủ |
| 383 | `SubmissionOrgaForm._configure_attendee_signup_required` (phương thức) | `src/pretalx/submission/interfaces/forms/submission.py:419-454` | 13 | 8/8 | 100.0% | Đã phủ |
| 384 | `SubmissionOrgaForm.clean` (phương thức) | `src/pretalx/submission/interfaces/forms/submission.py:474-499` | 6 | 4/4 | 100.0% | Đã phủ |
| 385 | `CfP.tag_limits` (phương thức) | `src/pretalx/submission/models/cfp.py:208-210` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 386 | `Answer.answer_string` (phương thức) | `src/pretalx/submission/models/question.py:533-556` | 13 | 16/16 | 100.0% | Đã phủ |
| 387 | `ReviewScoreCategory.clean` (phương thức) | `src/pretalx/submission/models/review.py:60-65` | 3 | 2/2 | 100.0% | Đã phủ |
| 388 | `Submission.editable` (phương thức) | `src/pretalx/submission/models/submission.py:353-393` | 17 | 10/10 | 100.0% | Đã phủ |
| 389 | `Submission.integer_uuid` (phương thức) | `src/pretalx/submission/models/submission.py:508-529` | 3 | 2/2 | 100.0% | Đã phủ |
| 390 | `Submission.active_resources` (phương thức) | `src/pretalx/submission/models/submission.py:636-643` | 6 | — | N/A | Không ghi nhận cung nhánh |
| 391 | `Submission.requires_signup` (phương thức) | `src/pretalx/submission/models/submission.py:684-694` | 6 | 6/6 | 100.0% | Đã phủ |
| 392 | `SubmissionType.default_duration_display` (phương thức) | `src/pretalx/submission/models/type.py:87-91` | 2 | 2/2 | 100.0% | Đã phủ |
| 393 | `reviewer_can_create_tags` (hàm) | `src/pretalx/submission/rules.py:12-16` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 394 | `can_be_removed` (hàm) | `src/pretalx/submission/rules.py:81-82` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 395 | `can_view_reviewer_names` (hàm) | `src/pretalx/submission/rules.py:114-117` | 2 | — | N/A | Không ghi nhận cung nhánh |
| 396 | `get_option_count_help_text` (hàm) | `src/pretalx/submission/validators/question.py:11-28` | 8 | 8/8 | 100.0% | Đã phủ |
| 397 | `validate_option_count` (hàm) | `src/pretalx/submission/validators/question.py:31-38` | 6 | 2/2 | 100.0% | Đã phủ |
| 398 | `validate_resource_link_xor_file` (hàm) | `src/pretalx/submission/validators/resource.py:8-14` | 5 | 4/4 | 100.0% | Đã phủ |
| 399 | `validate_speakers_within_limit` (hàm) | `src/pretalx/submission/validators/speaker.py:11-34` | 3 | 4/4 | 100.0% | Đã phủ |
| 400 | `validate_unique_track_name` (hàm) | `src/pretalx/submission/validators/track.py:8-19` | 5 | 4/4 | 100.0% | Đã phủ |
