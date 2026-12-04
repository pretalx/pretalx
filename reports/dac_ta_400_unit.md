# Đặc tả 400 unit — pretalx

Tài liệu gộp 34 đợt đặc tả đơn vị của dự án pretalx (repo `mchienn/pretalx`), phục vụ bài tập Kiểm thử phần 1. Mã nguồn đặc tả: `src/pretalx/`. Số `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Mỗi quy tắc `Rn` ghi số dòng mã tương ứng để đối chiếu. Dòng kết thúc của hàm (trong tiêu đề và bảng tra cứu) là `end_lineno` của cây cú pháp (AST). Giá trị này trùng với `endline` của Radon 6.0.1; cột `line_end` trong CSV mẫu lệch so với giá trị này ở 66 hàm. Mục "Bảng tra cứu" liệt kê đủ 400 unit theo thứ tự `#`.

**Quy ước:** `CC` là độ phức tạp vòng được Radon tính từ các điểm quyết định trong hàm, ví dụ `if`, `for`, `while`, `except` và một số biểu thức điều kiện. Đây không phải số nhánh đã chạy trong thực nghiệm, cũng không phải báo cáo độ bao phủ nhánh C2. CC trong bảng được lấy từ đầu ra của Radon (`reports/unit_branch_sample_400.csv`) và có thể dùng để chọn unit phức tạp; độ bao phủ C2 phải được xác định bằng test chạy và công cụ đo coverage.

## Mục lục theo đợt

| Đợt | Nội dung |
|---|---|
| 1 | Các unit U-01 đến U-07 (`cfp/forms.py`, `schedule/validators/slot.py`) |
| 2 | nhóm CfP (16 unit trong mẫu 400) |
| 3 | `common/tables/table.py` (13 unit trong mẫu 400) |
| 4 | `common/tables/columns.py` và `export.py` (13 unit trong mẫu 400) |
| 5 | bộ lọc bảng và bảng ban tổ chức (18 unit trong mẫu 400) |
| 6 | `orga/views/cfp.py` và `review.py` (20 unit trong mẫu 400) |
| 7 | `orga/views/` (submission, schedule, speaker, exports) (18 unit trong mẫu 400) |
| 8 | `common/views/generic.py` và `mixins.py` (17 unit trong mẫu 400) |
| 9 | `common/forms/` (19 unit trong mẫu 400) |
| 10 | `submission/` (16 unit trong mẫu 400) |
| 11 | `schedule/` (22 unit trong mẫu 400) |
| 12 | `mail/` và `person/` (16 unit trong mẫu 400) |
| 13 | phần còn lại của `mail/` và `person/` (30 unit trong mẫu 400) |
| 14 | `api/` (24 unit trong mẫu 400) |
| 15 | `common/` (25 unit CC 2–4 trong mẫu 400) |
| 16 | 25 unit CC thấp còn lại trong mẫu 400 |
| 17 | 22 unit CC thấp còn lại trong mẫu 400 |
| 18 | 18 unit CC 6–7 còn lại trong mẫu 400 |
| 19 | 16 unit CC 7–9 còn lại trong mẫu 400 |
| 20 | 12 unit CC 9–10 còn lại trong mẫu 400 |
| 21 | 8 unit CC 8–11 còn lại trong mẫu 400 |
| 22 | 4 unit CC 11–12 còn lại trong mẫu 400 |
| 23 | 4 unit CC 12–13 trong mẫu 400 |
| 24 | 4 unit CC 13–14 còn lại trong mẫu 400 |
| 25 | 3 unit CC 14 trong mẫu 400 |
| 26 | 3 unit CC 15–16 còn lại trong mẫu 400 |
| 27 | 4 unit CC 17 còn lại trong mẫu 400 |
| 28 | 4 unit CC 19 còn lại trong mẫu 400 |
| 29 | `render_diff` (CC 20) |
| 30 | `nav_typeahead` (CC 22) |
| 31 | `change_row` (CC 25) |
| 32 | `form_media` (CC 26) |
| 33 | `SubmissionOrgaForm.__init__` (CC 30) |
| 34 | `copy_event_data` (CC 33) |

## Bảng tra cứu 400 unit

| # | Hàm | Vị trí | CC | Đợt |
|---|---|---|---|---|
| 1 | `SpeakerProfileForm.__init__` | `person/interfaces/forms/profile.py:31-150` | 38 | 12 |
| 2 | `copy_event_data` | `event/domain/event.py:154-336` | 33 | 34 |
| 3 | `SubmissionOrgaForm.__init__` | `submission/interfaces/forms/submission.py:320-417` | 30 | 33 |
| 4 | `build_widget_data` | `schedule/interfaces/widget.py:9-145` | 29 | 11 |
| 5 | `_deserialize_changes` | `schedule/domain/changes.py:63-163` | 28 | 11 |
| 6 | `ReviewTable.__init__` | `orga/tables/submission.py:606-709` | 27 | 5 |
| 7 | `form_media` | `common/templatetags/form_media.py:33-93` | 26 | 32 |
| 8 | `SubmissionContent.form_valid` | `orga/views/submission.py:675-746` | 26 | 7 |
| 9 | `SubmitWizard.dispatch` | `cfp/views/wizard.py:51-112` | 25 | 2 |
| 10 | `change_row` | `common/templatetags/history.py:64-141` | 25 | 31 |
| 11 | `TableExportForm.__init__` | `common/forms/exports.py:27-105` | 24 | 9 |
| 12 | `bulk_create_drafts` | `mail/domain/queue.py:62-151` | 24 | 12 |
| 13 | `WriteSessionMailForm.clean` | `mail/interfaces/forms/compose.py:169-248` | 24 | 12 |
| 14 | `ScheduleData.data` | `schedule/interfaces/exporters.py:65-147` | 23 | 11 |
| 15 | `nav_typeahead` | `orga/views/typeahead.py:84-224` | 22 | 30 |
| 16 | `TablePreferencesForm.__init__` | `common/forms/tables.py:25-90` | 21 | 9 |
| 17 | `render_diff` | `common/text/diff.py:88-155` | 20 | 29 |
| 18 | `get_mail_context` | `mail/domain/context.py:85-121` | 20 | 12 |
| 19 | `merge_speaker_profiles` | `person/domain/profile.py:172-244` | 20 | 12 |
| 20 | `draw_grid_for_day` | `agenda/views/ascii.py:185-234` | 19 | 28 |
| 21 | `ApiPermission._has_permission` | `api/permissions.py:29-85` | 19 | 14 |
| 22 | `resolve_log_changes` | `common/log.py:193-251` | 19 | 28 |
| 23 | `XLSXSerializer.render` | `common/tables/export.py:249-331` | 19 | 4 |
| 24 | `check_access_permissions` | `event/validators/organiser.py:9-74` | 19 | 28 |
| 25 | `missing_questions_for_speaker` | `submission/domain/queries/question.py:137-182` | 19 | 28 |
| 26 | `InfoStep.done` | `cfp/flow/steps.py:218-287` | 18 | 2 |
| 27 | `QuestionColumn.value` | `common/tables/columns.py:527-557` | 18 | 4 |
| 28 | `get_talk_warnings` | `schedule/domain/warnings.py:20-135` | 18 | 11 |
| 29 | `SubmissionsEditView.form_valid` | `cfp/views/user.py:582-630` | 17 | 2 |
| 30 | `TableExportForm._get_columns` | `common/forms/exports.py:139-161` | 17 | 9 |
| 31 | `EventMiddleware.__call__` | `common/middleware/event.py:59-112` | 17 | 27 |
| 32 | `LogMixin.log_action` | `common/models/mixins.py:71-120` | 17 | 27 |
| 33 | `PretalxTable._apply_ordering` | `common/tables/table.py:435-501` | 17 | 3 |
| 34 | `etag_cache_page` | `common/views/cache.py:87-137` | 17 | 27 |
| 35 | `orga_events` | `orga/context_processors.py:23-82` | 17 | 27 |
| 36 | `ReviewTable._load_all_scores` | `orga/tables/submission.py:770-817` | 17 | 5 |
| 37 | `SpeakerMergeForm.__init__` | `person/interfaces/forms/profile.py:250-316` | 17 | 12 |
| 38 | `Submission.editable` | `submission/models/submission.py:353-393` | 17 | 10 |
| 39 | `talk_card` | `agenda/views/ascii.py:41-108` | 16 | 26 |
| 40 | `SubmitWizard.done` | `cfp/views/wizard.py:114-161` | 16 | 2 |
| 41 | `ProfilePictureField.clean` | `common/forms/fields.py:291-350` | 16 | 9 |
| 42 | `CfPEditorMixin._build_field_data` | `orga/views/cfp.py:975-1026` | 16 | 6 |
| 43 | `FrabJsonExporter._get_data` | `schedule/interfaces/exporters.py:199-313` | 16 | 11 |
| 44 | `ProfilePictureWidget.get_context` | `common/forms/widgets.py:747-786` | 15 | 9 |
| 45 | `activitylog_object_parts` | `common/log.py:504-560` | 15 | 26 |
| 46 | `Command.handle` | `common/management/commands/shell.py:59-141` | 15 | 26 |
| 47 | `ActionsColumn.render` | `common/tables/columns.py:376-418` | 15 | 4 |
| 48 | `build_changelog` | `schedule/domain/changelog.py:11-62` | 15 | 11 |
| 49 | `set_submission_state` | `submission/domain/submission.py:190-265` | 15 | 10 |
| 50 | `TalkSlotViewSet.get_queryset` | `api/views/schedule.py:312-379` | 14 | 14 |
| 51 | `get_font_css` | `common/fonts.py:63-101` | 14 | 24 |
| 52 | `process_image` | `common/image.py:124-184` | 14 | 24 |
| 53 | `EventDashboardView.get_attention_items` | `orga/views/dashboard.py:205-297` | 14 | 25 |
| 54 | `UserSettings.post` | `orga/views/person.py:81-128` | 14 | 25 |
| 55 | `ReviewDashboard.post` | `orga/views/review.py:143-212` | 14 | 6 |
| 56 | `calculate_schedule_changes` | `schedule/domain/changes.py:166-243` | 14 | 11 |
| 57 | `_handle_submission_move` | `schedule/domain/changes.py:246-286` | 14 | 11 |
| 58 | `apply_uploaded_options` | `submission/domain/question.py:42-90` | 14 | 25 |
| 59 | `draw_dt_line` | `agenda/views/ascii.py:127-182` | 13 | 23 |
| 60 | `AnswerViewSet.perform_create` | `api/views/question.py:285-323` | 13 | 14 |
| 61 | `RequestRequire.__init__` | `cfp/forms.py:103-158` | 13 | 23 |
| 62 | `FormLoggingMixin.form_valid` | `common/views/generic.py:134-168` | 13 | 8 |
| 63 | `AsyncFileDownloadMixin._check_task_status` | `common/views/mixins.py:587-630` | 13 | 8 |
| 64 | `QuestionView.form_valid` | `orga/views/cfp.py:415-462` | 13 | 6 |
| 65 | `EventDashboardView.get_context_data` | `orga/views/dashboard.py:314-466` | 13 | 24 |
| 66 | `create_submission` | `submission/domain/submission.py:36-103` | 13 | 10 |
| 67 | `SubmissionOrgaForm._configure_attendee_signup_required` | `submission/interfaces/forms/submission.py:419-454` | 13 | 24 |
| 68 | `Answer.answer_string` | `submission/models/question.py:533-556` | 13 | 10 |
| 69 | `ProfileView.post` | `cfp/views/user.py:141-199` | 12 | 2 |
| 70 | `HierarkeyMixin.save` | `common/forms/mixins.py:113-147` | 12 | 9 |
| 71 | `ProfilePictureWidget.picture_options` | `common/forms/widgets.py:700-745` | 12 | 9 |
| 72 | `SessionMiddleware.process_response` | `common/middleware/domains.py:29-69` | 12 | 22 |
| 73 | `LogMixin.get_instance_data` | `common/models/mixins.py:128-169` | 12 | 22 |
| 74 | `XLSXSerializer.format_value` | `common/tables/export.py:226-247` | 12 | 4 |
| 75 | `log_initial` | `common/text/console.py:91-136` | 12 | 22 |
| 76 | `update_check` | `common/update_check.py:65-118` | 12 | 23 |
| 77 | `save_draft` | `mail/domain/queue.py:25-59` | 12 | 12 |
| 78 | `resolve_envelope` | `mail/domain/smtp.py:102-127` | 12 | 12 |
| 79 | `MailSettingsForm.clean` | `mail/interfaces/forms/config.py:92-146` | 12 | 12 |
| 80 | `User.get_permissions_for_event` | `person/models/user.py:334-371` | 12 | 12 |
| 81 | `_serialize_changes` | `schedule/domain/changes.py:16-60` | 12 | 11 |
| 82 | `_overlapping_pks` | `schedule/domain/warnings.py:239-261` | 12 | 11 |
| 83 | `available_submission_types_for_submitter` | `submission/domain/submission.py:685-724` | 12 | 10 |
| 84 | `ReviewScoreCategoryForm.clean` | `submission/interfaces/forms/review.py:196-219` | 12 | 23 |
| 85 | `widget_data` | `agenda/views/widget.py:85-127` | 11 | 21 |
| 86 | `ReviewViewSet.get_queryset` | `api/views/review.py:109-161` | 11 | 14 |
| 87 | `check_system_email` | `common/checks.py:119-158` | 11 | 21 |
| 88 | `Command.build_cfp_stage` | `common/management/commands/create_test_event.py:168-229` | 11 | 21 |
| 89 | `EventMiddleware._handle_domain` | `common/middleware/event.py:186-228` | 11 | 21 |
| 90 | `PretalxTable.order_by` | `common/tables/table.py:306-335` | 11 | 3 |
| 91 | `PretalxTable._set_columns` | `common/tables/table.py:385-413` | 11 | 3 |
| 92 | `PretalxTable._merge_ordering` | `common/tables/table.py:518-528` | 11 | 3 |
| 93 | `PretalxTable.configure` | `common/tables/table.py:530-578` | 11 | 3 |
| 94 | `shortlink_view` | `common/views/shortlink.py:18-46` | 11 | 22 |
| 95 | `_scan_markdown_state` | `mail/domain/preview.py:27-41` | 11 | 12 |
| 96 | `send_draft` | `mail/domain/send.py:53-108` | 11 | 12 |
| 97 | `MailDetailForm.save` | `mail/interfaces/forms/queued_mail.py:48-76` | 11 | 12 |
| 98 | `QuestionView.base_search_url` | `orga/views/cfp.py:362-381` | 11 | 6 |
| 99 | `BulkTagging.post` | `orga/views/review.py:409-450` | 11 | 6 |
| 100 | `get_all_talk_warnings` | `schedule/domain/warnings.py:171-236` | 11 | 11 |
| 101 | `get_line_parts` | `agenda/views/ascii.py:111-124` | 10 | 20 |
| 102 | `ScheduleView.get` | `agenda/views/schedule.py:143-172` | 10 | 20 |
| 103 | `get_font_definitions` | `common/fonts.py:23-60` | 10 | 20 |
| 104 | `Command.handle` | `common/management/commands/init.py:56-128` | 10 | 20 |
| 105 | `EventPluginSignal._is_active` | `common/signals.py:40-58` | 10 | 20 |
| 106 | `EventForm.__init__` | `event/interfaces/forms/event.py:191-248` | 10 | 20 |
| 107 | `PreferencesView.post` | `orga/views/person.py:185-235` | 10 | 20 |
| 108 | `questions_for_user` | `submission/domain/queries/question.py:53-90` | 10 | 21 |
| 109 | `_resolve_fonts` | `submission/interfaces/cards.py:165-201` | 10 | 21 |
| 110 | `QuestionOrgaForm.clean_options` | `submission/interfaces/forms/question.py:463-482` | 10 | 21 |
| 111 | `SubmissionInfoForm._prefill_initial` | `submission/interfaces/forms/submission.py:78-94` | 10 | 21 |
| 112 | `AnswerSerializer.validate` | `api/serializers/question.py:274-297` | 9 | 14 |
| 113 | `SubmissionSerializer.get_resources` | `api/serializers/submission.py:280-289` | 9 | 14 |
| 114 | `generic_event_prefetch` | `common/domain/queries/log.py:14-45` | 9 | 19 |
| 115 | `EnhancedSelectMixin.create_option` | `common/forms/widgets.py:311-328` | 9 | 9 |
| 116 | `settings_snapshot` | `common/log.py:152-174` | 9 | 19 |
| 117 | `EventMiddleware._select_locale` | `common/middleware/event.py:269-294` | 9 | 19 |
| 118 | `RejectInvalidInputMiddleware.process_request` | `common/middleware/security.py:31-52` | 9 | 19 |
| 119 | `form_errors` | `common/templatetags/form_errors.py:28-52` | 9 | 20 |
| 120 | `Event.clean` | `event/models/event.py:465-481` | 9 | 20 |
| 121 | `filter_recipients` | `mail/domain/smtp.py:79-99` | 9 | 12 |
| 122 | `serialize_slot` | `orga/views/schedule.py:243-277` | 9 | 7 |
| 123 | `QuestionAnswerFilter.filter` | `submission/interfaces/filters.py:120-136` | 9 | 20 |
| 124 | `QuestionOrgaForm._get_pending_option_count` | `submission/interfaces/forms/question.py:484-496` | 9 | 20 |
| 125 | `ReviewScoreCategoryForm.save` | `submission/interfaces/forms/review.py:221-239` | 9 | 20 |
| 126 | `SpeakerSerializer.get_answers` | `api/serializers/speaker.py:67-79` | 8 | 14 |
| 127 | `SubmissionViewSet.get_queryset` | `api/views/submission.py:258-295` | 8 | 14 |
| 128 | `CfPFlow.__init__` | `cfp/flow/flow.py:45-65` | 8 | 2 |
| 129 | `CfPFlow.update_field_config` | `cfp/flow/flow.py:149-168` | 8 | 2 |
| 130 | `LocaleSet.get` | `cfp/views/locale.py:17-42` | 8 | 2 |
| 131 | `parse_attributes` | `common/components.py:91-113` | 8 | 19 |
| 132 | `get_language_from_query` | `common/middleware/locale.py:22-38` | 8 | 19 |
| 133 | `_remap_filter` | `common/receivers.py:65-83` | 8 | 19 |
| 134 | `EventPluginSignal.send` | `common/signals.py:60-89` | 8 | 19 |
| 135 | `CSVSerializer.format_value` | `common/tables/export.py:136-148` | 8 | 4 |
| 136 | `QuestionColumnMixin._load_all_answers` | `common/tables/table.py:77-105` | 8 | 3 |
| 137 | `PretalxTable.has_event_permission` | `common/tables/table.py:163-171` | 8 | 3 |
| 138 | `PretalxTable.as_values` | `common/tables/table.py:249-258` | 8 | 3 |
| 139 | `CRUDView.get_url_pattern` | `common/views/generic.py:629-640` | 8 | 8 |
| 140 | `post_create_event` | `event/domain/event.py:54-84` | 8 | 19 |
| 141 | `EventWizardPluginForm.__init__` | `event/interfaces/forms/event.py:701-735` | 8 | 19 |
| 142 | `get_used_placeholders` | `mail/domain/placeholders.py:372-384` | 8 | 12 |
| 143 | `CfPEditorMixin._get_ordered_field_keys` | `orga/views/cfp.py:961-973` | 8 | 6 |
| 144 | `TalkUpdate.patch` | `orga/views/schedule.py:385-415` | 8 | 7 |
| 145 | `_signup_capacity_warnings` | `schedule/domain/warnings.py:138-168` | 8 | 11 |
| 146 | `reorder_speakers` | `submission/domain/submission.py:526-550` | 8 | 10 |
| 147 | `get_option_count_help_text` | `submission/validators/question.py:11-28` | 8 | 19 |
| 148 | `SpeakerView.get_context_data` | `agenda/views/speaker.py:72-98` | 7 | 18 |
| 149 | `CfPFormMixin._update_cfp_texts` | `cfp/forms.py:77-90` | 7 | 18 |
| 150 | `PretalxCeleryExceptionReporter.get_extra_intro` | `common/exceptions.py:89-99` | 7 | 18 |
| 151 | `JsonSubfieldMixin.__init__` | `common/forms/mixins.py:42-56` | 7 | 9 |
| 152 | `FunctionOrderMixin.__init__` | `common/tables/columns.py:62-85` | 7 | 4 |
| 153 | `TemplateColumn.render` | `common/tables/columns.py:174-216` | 7 | 4 |
| 154 | `ActionsColumn._render_button` | `common/tables/columns.py:330-354` | 7 | 4 |
| 155 | `ChoiceFilter._grouped_choices` | `common/tables/filters.py:311-321` | 7 | 5 |
| 156 | `TableFilterSet.values` | `common/tables/filters.py:507-522` | 7 | 5 |
| 157 | `task_cleanup_file` | `common/tasks.py:55-88` | 7 | 18 |
| 158 | `datetimerange` | `common/templatetags/datetimerange.py:49-74` | 7 | 18 |
| 159 | `daterange_es` | `common/text/daterange.py:37-59` | 7 | 18 |
| 160 | `Button.__init__` | `common/ui.py:23-55` | 7 | 18 |
| 161 | `OrgaTableMixin.get_paginate_by` | `common/views/generic.py:672-686` | 7 | 8 |
| 162 | `OrgaTableMixin.get_table_pagination` | `common/views/generic.py:712-728` | 7 | 8 |
| 163 | `AsyncFileDownloadMixin.handle_async_download` | `common/views/mixins.py:548-566` | 7 | 8 |
| 164 | `AsyncTaskProgressMixin._check_task_progress` | `common/views/mixins.py:719-748` | 7 | 8 |
| 165 | `custom_domain_points_to_site` | `event/validators/event.py:114-146` | 7 | 18 |
| 166 | `ReviewAssignmentForm.__init__` | `orga/forms/review.py:36-70` | 7 | 18 |
| 167 | `AddSpeakerForm.__init__` | `orga/forms/submission.py:96-133` | 7 | 19 |
| 168 | `AddSpeakerForm._resolve_speaker` | `orga/forms/submission.py:241-257` | 7 | 19 |
| 169 | `QuestionView.get_context_data` | `orga/views/cfp.py:383-413` | 7 | 6 |
| 170 | `EventLive.post` | `orga/views/event.py:229-253` | 7 | 19 |
| 171 | `BulkReview.post` | `orga/views/review.py:342-375` | 7 | 6 |
| 172 | `TalkList.post` | `orga/views/schedule.py:311-338` | 7 | 7 |
| 173 | `UserEventPreferences._retrieve_parent` | `person/models/preferences.py:46-71` | 7 | 12 |
| 174 | `merged_speaker_availabilities` | `schedule/domain/availability.py:24-53` | 7 | 11 |
| 175 | `build_slot_vevent` | `schedule/domain/ical.py:25-51` | 7 | 11 |
| 176 | `TalkSlot.clean` | `schedule/models/slot.py:138-154` | 7 | 11 |
| 177 | `validate_slot_within_event` | `schedule/validators/slot.py:8-14` | 7 | 19 |
| 178 | `InfoForm.clean_additional_speaker` | `submission/interfaces/forms/submission.py:284-308` | 7 | 19 |
| 179 | `SpeakerOrgaSerializer.__init__` | `api/serializers/speaker.py:115-124` | 6 | 14 |
| 180 | `SubmissionSerializer.get_tags` | `api/serializers/submission.py:269-277` | 6 | 14 |
| 181 | `FeedbackViewSet.get_queryset` | `api/views/feedback.py:72-91` | 6 | 14 |
| 182 | `RequestRequire.get_help_text` | `cfp/forms.py:161-181` | 6 | 17 |
| 183 | `RequestRequire.validate_tag_count` | `cfp/forms.py:218-225` | 6 | 18 |
| 184 | `TableExportForm._get_ordering` | `common/forms/exports.py:163-170` | 6 | 9 |
| 185 | `LogMixin.delete` | `common/models/mixins.py:181-192` | 6 | 18 |
| 186 | `PretalxTable._validate_ordering` | `common/tables/table.py:422-433` | 6 | 3 |
| 187 | `validate_key` | `common/text/css.py:112-130` | 6 | 18 |
| 188 | `validate_attendee_signup_settings` | `event/validators/event.py:26-39` | 6 | 18 |
| 189 | `assert_rendered` | `mail/domain/render.py:24-42` | 6 | 13 |
| 190 | `HtmlExportDownloadView.get` | `orga/views/exports.py:368-376` | 6 | 7 |
| 191 | `create_speaker_profile` | `person/domain/profile.py:21-41` | 6 | 13 |
| 192 | `shred_user` | `person/domain/user.py:105-131` | 6 | 13 |
| 193 | `get_client_ip` | `person/interfaces/forms/auth.py:41-58` | 6 | 13 |
| 194 | `update_review_phase` | `submission/domain/review.py:94-112` | 6 | 18 |
| 195 | `QuestionsForm.save` | `submission/interfaces/forms/question.py:361-389` | 6 | 18 |
| 196 | `SubmissionInfoForm._configure_submission_types` | `submission/interfaces/forms/submission.py:139-156` | 6 | 18 |
| 197 | `SubmissionOrgaForm.clean` | `submission/interfaces/forms/submission.py:474-499` | 6 | 18 |
| 198 | `Submission.active_resources` | `submission/models/submission.py:636-643` | 6 | 10 |
| 199 | `Submission.requires_signup` | `submission/models/submission.py:684-694` | 6 | 10 |
| 200 | `validate_option_count` | `submission/validators/question.py:31-38` | 6 | 18 |
| 201 | `event_talk_urls` | `agenda/html_export.py:83-90` | 5 | 17 |
| 202 | `ProfileStep.set_data` | `cfp/flow/steps.py:427-438` | 5 | 2 |
| 203 | `RequestRequire.validate_field_length` | `cfp/forms.py:184-195` | 5 | 17 |
| 204 | `I18nLabelMixin.id_for_label` | `common/forms/widgets.py:230-241` | 5 | 9 |
| 205 | `TableExport.config` | `common/models/exports.py:65-73` | 5 | 17 |
| 206 | `StaleTolerantGenericForeignKeyDescriptor.__get__` | `common/models/fields.py:44-54` | 5 | 17 |
| 207 | `filters_to_querydict` | `common/tables/export.py:366-373` | 5 | 4 |
| 208 | `PretalxTable._reflect_data_ordering` | `common/tables/table.py:277-288` | 5 | 3 |
| 209 | `PretalxTable._is_model_field` | `common/tables/table.py:503-512` | 5 | 3 |
| 210 | `task_process_image` | `common/tasks.py:18-30` | 5 | 17 |
| 211 | `apply_date_edit` | `event/domain/event.py:361-391` | 5 | 17 |
| 212 | `user_teams_in_organiser` | `event/domain/queries/team.py:54-67` | 5 | 17 |
| 213 | `can_view_speaker_names` | `orga/rules.py:8-18` | 5 | 17 |
| 214 | `QuestionView.order_handler` | `orga/views/cfp.py:261-277` | 5 | 6 |
| 215 | `ReviewSubmission.form_valid` | `orga/views/review.py:679-691` | 5 | 6 |
| 216 | `ReviewSubmission.post` | `orga/views/review.py:693-706` | 5 | 6 |
| 217 | `ScheduleAvailabilities.get` | `orga/views/schedule.py:358-371` | 5 | 7 |
| 218 | `SubmissionContent._formset` | `orga/views/submission.py:576-596` | 5 | 7 |
| 219 | `SpeakerLoginInfoForm.clean` | `person/interfaces/forms/auth.py:185-200` | 5 | 13 |
| 220 | `search_submissions` | `submission/domain/queries/submission.py:91-116` | 5 | 17 |
| 221 | `ReviewForm.clean` | `submission/interfaces/forms/review.py:328-345` | 5 | 17 |
| 222 | `validate_resource_link_xor_file` | `submission/validators/resource.py:8-14` | 5 | 17 |
| 223 | `validate_unique_track_name` | `submission/validators/track.py:8-19` | 5 | 17 |
| 224 | `is_agenda_visible` | `agenda/rules.py:39-46` | 4 | 17 |
| 225 | `ScheduleMixin.get_object` | `agenda/views/schedule.py:59-72` | 4 | 17 |
| 226 | `TiebreakerOrderingFilter.get_ordering` | `api/filters/ordering.py:11-18` | 4 | 14 |
| 227 | `InfoStep.get_form_initial` | `cfp/flow/steps.py:65-75` | 4 | 2 |
| 228 | `AvailabilitiesField._parse_availabilities_json` | `common/forms/fields.py:574-598` | 4 | 9 |
| 229 | `JsonSubfieldMixin._apply_json_subfields` | `common/forms/mixins.py:58-67` | 4 | 9 |
| 230 | `TablePreferencesForm._is_configurable` | `common/forms/tables.py:92-99` | 4 | 9 |
| 231 | `settings_keys` | `common/log.py:96-106` | 4 | 15 |
| 232 | `drop_sensitive_keys` | `common/models/mixins.py:29-36` | 4 | 15 |
| 233 | `PretalxTable.export_columns` | `common/tables/table.py:241-247` | 4 | 3 |
| 234 | `PretalxTable.current_ordering` | `common/tables/table.py:362-371` | 4 | 3 |
| 235 | `task_generate_thumbnails` | `common/tasks.py:34-51` | 4 | 15 |
| 236 | `times` | `common/templatetags/times.py:11-20` | 4 | 15 |
| 237 | `detect_markdown` | `common/text/diff.py:32-36` | 4 | 15 |
| 238 | `CRUDView.get_success_url` | `common/views/generic.py:455-460` | 4 | 8 |
| 239 | `GenericVerifyView.render_result` | `common/views/verification.py:131-138` | 4 | 15 |
| 240 | `build_session_mail_task_data` | `mail/domain/compose.py:37-51` | 4 | 13 |
| 241 | `MailContext.render_placeholder` | `mail/domain/context.py:54-67` | 4 | 13 |
| 242 | `_validate_safe_extra_context` | `mail/domain/context.py:124-139` | 4 | 13 |
| 243 | `mail_backend_for_event` | `mail/domain/smtp.py:39-57` | 4 | 13 |
| 244 | `MailTemplateForm.__init__` | `mail/interfaces/forms/template.py:19-29` | 4 | 13 |
| 245 | `task_create_mails_for_template` | `mail/tasks.py:148-177` | 4 | 13 |
| 246 | `SubmissionValuesMixin.get_filter_options` | `orga/tables/submission.py:178-183` | 4 | 5 |
| 247 | `ReviewTable.get_can_see_all_reviews` | `orga/tables/submission.py:712-715` | 4 | 5 |
| 248 | `get_field_label` | `orga/views/cfp.py:839-847` | 4 | 6 |
| 249 | `MailDetail.form_valid` | `orga/views/mails.py:329-348` | 4 | 17 |
| 250 | `Anonymise.form_valid` | `orga/views/submission.py:888-897` | 4 | 7 |
| 251 | `is_only_reviewer` | `person/rules.py:29-35` | 4 | 13 |
| 252 | `is_deletable_speaker_profile` | `person/rules.py:45-55` | 4 | 13 |
| 253 | `Availability.union` | `schedule/models/availability.py:144-161` | 4 | 11 |
| 254 | `set_pending_state` | `submission/domain/submission.py:407-419` | 4 | 10 |
| 255 | `SubmissionCard.draw` | `submission/interfaces/cards.py:107-162` | 4 | 17 |
| 256 | `_build_datetime` | `submission/interfaces/forms/question.py:193-210` | 4 | 17 |
| 257 | `version_prefix` | `agenda/views/widget.py:65-71` | 3 | 16 |
| 258 | `AnswerCreateSerializer.__init__` | `api/serializers/question.py:338-353` | 3 | 14 |
| 259 | `TalkSlotOrgaSerializer.validate_description` | `api/serializers/schedule.py:136-141` | 3 | 14 |
| 260 | `QuestionViewSet.icon` | `api/views/question.py:138-146` | 3 | 14 |
| 261 | `RoomViewSet.get_unversioned_serializer_class` | `api/views/room.py:62-65` | 3 | 14 |
| 262 | `TemplateFlowStep.get_context_data` | `cfp/flow/base.py:113-126` | 3 | 2 |
| 263 | `ProfileView.profile_form` | `cfp/views/user.py:103-115` | 3 | 2 |
| 264 | `SubmissionConfirmView.dispatch` | `cfp/views/user.py:336-343` | 3 | 2 |
| 265 | `SubmissionsEditView.signup_enabled` | `cfp/views/user.py:499-504` | 3 | 2 |
| 266 | `check_admin_email` | `common/checks.py:103-115` | 3 | 15 |
| 267 | `check_pillow_webp` | `common/checks.py:247-266` | 3 | 15 |
| 268 | `PretalxAdminEmailHandler.emit` | `common/exceptions.py:110-114` | 3 | 15 |
| 269 | `CssField.has_changed` | `common/forms/fields.py:238-242` | 3 | 9 |
| 270 | `DateTimeField.to_python` | `common/forms/fields.py:377-386` | 3 | 9 |
| 271 | `add_attribute` | `common/forms/widgets.py:28-33` | 3 | 9 |
| 272 | `Command.build_room` | `common/management/commands/create_test_event.py:134-144` | 3 | 15 |
| 273 | `_score_prefix` | `common/receivers.py:29-33` | 3 | 15 |
| 274 | `generate_script_tag` | `common/templatetags/vite.py:27-33` | 3 | 15 |
| 275 | `get_database_info` | `common/update_check.py:35-46` | 3 | 15 |
| 276 | `error_view` | `common/views/errors.py:106-123` | 3 | 15 |
| 277 | `OrgaTableMixin.get_queryset` | `common/views/generic.py:662-670` | 3 | 8 |
| 278 | `ActionConfirmMixin.action_back_url` | `common/views/mixins.py:435-441` | 3 | 8 |
| 279 | `ActionConfirmMixin.get_context_data` | `common/views/mixins.py:449-458` | 3 | 8 |
| 280 | `LargeResultSetPaginator.page` | `common/views/pagination.py:56-63` | 3 | 15 |
| 281 | `_is_samesite_referer` | `common/views/redirect.py:17-28` | 3 | 15 |
| 282 | `EventWizardOrganiserForm.submitted_organiser` | `event/interfaces/forms/event.py:504-512` | 3 | 16 |
| 283 | `can_change_any_organiser_settings` | `event/rules.py:67-70` | 3 | 16 |
| 284 | `render_to_mail` | `mail/domain/render.py:61-102` | 3 | 13 |
| 285 | `MailSettingsForm.__init__` | `mail/interfaces/forms/config.py:86-90` | 3 | 13 |
| 286 | `SubmissionValuesMixin._anonymisable` | `orga/tables/submission.py:131-134` | 3 | 5 |
| 287 | `TestMailView.post` | `orga/views/admin.py:69-106` | 3 | 16 |
| 288 | `VerifyView.get_success_url` | `orga/views/auth.py:83-87` | 3 | 16 |
| 289 | `QuestionView.get_generic_title` | `orga/views/cfp.py:279-287` | 3 | 6 |
| 290 | `TeamMemberDelete.post` | `orga/views/organiser.py:289-304` | 3 | 16 |
| 291 | `OrganiserDetail.get_context_data` | `orga/views/organiser.py:336-343` | 3 | 16 |
| 292 | `ReviewSubmission.qform` | `orga/views/review.py:622-631` | 3 | 6 |
| 293 | `ReviewAssignment.form_type` | `orga/views/review.py:823-827` | 3 | 6 |
| 294 | `RoomHide.perform_action` | `orga/views/schedule.py:550-558` | 3 | 7 |
| 295 | `SpeakerCreate.form_valid` | `orga/views/speaker.py:81-91` | 3 | 7 |
| 296 | `SubmissionDelete.action_text` | `orga/views/submission.py:337-346` | 3 | 7 |
| 297 | `SubmissionSpeakersReorder.post` | `orga/views/submission.py:421-431` | 3 | 7 |
| 298 | `set_verification_state` | `person/domain/verification.py:304-321` | 3 | 13 |
| 299 | `UserForm._increment_rate_limit` | `person/interfaces/forms/auth.py:348-353` | 3 | 13 |
| 300 | `UserForm._clean_register` | `person/interfaces/forms/auth.py:377-397` | 3 | 13 |
| 301 | `SpeakerAvailabilityForm.save` | `person/interfaces/forms/profile.py:200-209` | 3 | 13 |
| 302 | `get_full_notifications` | `schedule/domain/notifications.py:37-48` | 3 | 11 |
| 303 | `TalkSlot.signup_status` | `schedule/models/slot.py:201-206` | 3 | 11 |
| 304 | `redeem_access_code` | `submission/domain/access_code.py:24-36` | 3 | 16 |
| 305 | `submission_state_facets` | `submission/domain/queries/submission.py:196-215` | 3 | 17 |
| 306 | `SubmitterAccessCodeForm.__init__` | `submission/interfaces/forms/access_code.py:17-30` | 3 | 17 |
| 307 | `_build_boolean` | `submission/interfaces/forms/question.py:70-78` | 3 | 17 |
| 308 | `ReviewScoreCategory.clean` | `submission/models/review.py:60-65` | 3 | 10 |
| 309 | `Submission.integer_uuid` | `submission/models/submission.py:508-529` | 3 | 10 |
| 310 | `validate_speakers_within_limit` | `submission/validators/speaker.py:11-35` | 3 | 17 |
| 311 | `event_uses_feedback` | `agenda/rules.py:88-90` | 2 | 16 |
| 312 | `draw_ascii_schedule` | `agenda/views/ascii.py:249-252` | 2 | 16 |
| 313 | `SignupMixin.dispatch` | `agenda/views/talk.py:319-326` | 2 | 16 |
| 314 | `FeedbackWriteSerializer.__init__` | `api/serializers/feedback.py:26-30` | 2 | 14 |
| 315 | `MailTemplateSerializer.validate_subject` | `api/serializers/mail.py:22-25` | 2 | 14 |
| 316 | `AnswerOptionViewSet.get_queryset` | `api/views/question.py:184-194` | 2 | 14 |
| 317 | `AnswerOptionViewSet.get_unversioned_serializer_class` | `api/views/question.py:196-199` | 2 | 14 |
| 318 | `ScheduleViewSet.release` | `api/views/schedule.py:174-198` | 2 | 14 |
| 319 | `SpeakerViewSet.can_change_submissions` | `api/views/speaker.py:95-98` | 2 | 14 |
| 320 | `SpeakerViewSet.get_serializer_context` | `api/views/speaker.py:117-130` | 2 | 14 |
| 321 | `TeamViewSet.invite` | `api/views/team.py:107-121` | 2 | 14 |
| 322 | `EventStartpage.access_code` | `cfp/views/event.py:51-56` | 2 | 2 |
| 323 | `DeleteAccountView.post` | `cfp/views/user.py:635-642` | 2 | 2 |
| 324 | `ImageField.validate` | `common/forms/fields.py:181-185` | 2 | 9 |
| 325 | `CssField.clean` | `common/forms/fields.py:214-220` | 2 | 9 |
| 326 | `_save_image_as_webp` | `common/image.py:76-103` | 2 | 15 |
| 327 | `get_thumbnail_field_name` | `common/image.py:187-191` | 2 | 15 |
| 328 | `SessionValidityMiddleware.__call__` | `common/middleware/security.py:64-65` | 2 | 15 |
| 329 | `SessionValidityMiddleware.login_url` | `common/middleware/security.py:95-97` | 2 | 15 |
| 330 | `CachedFile.session_key_for_request` | `common/models/file.py:44-46` | 2 | 15 |
| 331 | `ActivityLog.json_data` | `common/models/log.py:62-64` | 2 | 15 |
| 332 | `ColourColumn.value` | `common/tables/columns.py:145-148` | 2 | 4 |
| 333 | `QuestionColumn.apply_custom_ordering` | `common/tables/columns.py:497-507` | 2 | 4 |
| 334 | `TableSerializer.__init__` | `common/tables/export.py:47-49` | 2 | 4 |
| 335 | `render_export` | `common/tables/export.py:414-421` | 2 | 4 |
| 336 | `TableFilter.field` | `common/tables/filters.py:125-126` | 2 | 5 |
| 337 | `TableFilter.template_name` | `common/tables/filters.py:133-135` | 2 | 5 |
| 338 | `BooleanFilter.get_pills` | `common/tables/filters.py:403-404` | 2 | 5 |
| 339 | `TableFilterSet.filtered_count` | `common/tables/filters.py:602-605` | 2 | 5 |
| 340 | `title_segment` | `common/templatetags/page_title.py:10-13` | 2 | 15 |
| 341 | `render_markdown_plaintext` | `common/templatetags/rich_text.py:377-382` | 2 | 15 |
| 342 | `_channel_luminance` | `common/ui.py:112-113` | 2 | 15 |
| 343 | `CreateOrUpdateView.get_log_action` | `common/views/generic.py:190-191` | 2 | 8 |
| 344 | `CRUDView.permission_object` | `common/views/generic.py:520-523` | 2 | 8 |
| 345 | `CRUDView.get_back_button` | `common/views/generic.py:540-541` | 2 | 8 |
| 346 | `OrgaTableMixin._clamp_page_size` | `common/views/generic.py:688-693` | 2 | 8 |
| 347 | `OrgaTableMixin.get_table_kwargs` | `common/views/generic.py:704-710` | 2 | 8 |
| 348 | `Filterable.filterset` | `common/views/mixins.py:84-94` | 2 | 8 |
| 349 | `EventForm._init_attendee_signup_fields` | `event/interfaces/forms/event.py:250-268` | 2 | 16 |
| 350 | `BaseEventExtraLinkFormSet.save_new` | `event/interfaces/forms/event.py:429-434` | 2 | 16 |
| 351 | `TrustedPlainMailTextPlaceholder.render` | `mail/domain/placeholders.py:165-166` | 2 | 13 |
| 352 | `BaseRichMailTextPlaceholder.explanation` | `mail/domain/placeholders.py:196-197` | 2 | 13 |
| 353 | `render_template_to_mail` | `mail/domain/render.py:119-148` | 2 | 13 |
| 354 | `deliver_payload` | `mail/domain/smtp.py:202-238` | 2 | 13 |
| 355 | `expire_stale_mails_periodic` | `mail/receivers.py:15-20` | 2 | 13 |
| 356 | `task_send_outbox_mails` | `mail/tasks.py:181-199` | 2 | 13 |
| 357 | `ReviewAssignImportForm.clean_import_file` | `orga/forms/review.py:243-249` | 2 | 16 |
| 358 | `RemoveSpeakerForm.__init__` | `orga/forms/submission.py:45-48` | 2 | 16 |
| 359 | `AddSpeakerForm._render_invite` | `orga/forms/submission.py:135-154` | 2 | 16 |
| 360 | `add_html_below_session_pages` | `orga/receivers.py:37-45` | 2 | 16 |
| 361 | `SubmitterAccessCodeTable.render_maximum_uses` | `orga/tables/cfp.py:77-78` | 2 | 5 |
| 362 | `SubmitterAccessCodeTable.value_submission_types` | `orga/tables/cfp.py:83-86` | 2 | 5 |
| 363 | `TrackTable.__init__` | `orga/tables/cfp.py:181-185` | 2 | 5 |
| 364 | `SpeakerInformationTable.__init__` | `orga/tables/speaker.py:63-67` | 2 | 5 |
| 365 | `SpeakerTable.value_has_arrived` | `orga/tables/speaker.py:285-288` | 2 | 5 |
| 366 | `SpeakerTable.render_speaker_type` | `orga/tables/speaker.py:318-321` | 2 | 5 |
| 367 | `ReviewTable._raw_score` | `orga/tables/submission.py:506-507` | 2 | 5 |
| 368 | `RecoverView.dispatch` | `orga/views/auth.py:126-131` | 2 | 16 |
| 369 | `CfPTextDetail.form_valid` | `orga/views/cfp.py:158-179` | 2 | 6 |
| 370 | `QuestionView.target_tables` | `orga/views/cfp.py:250-251` | 2 | 6 |
| 371 | `AccessCodeView.get_context_data` | `orga/views/cfp.py:766-774` | 2 | 6 |
| 372 | `EventReviewSettings.scores_formset` | `orga/views/event.py:423-439` | 2 | 16 |
| 373 | `TableExportView.get_queryset` | `orga/views/exports.py:58-64` | 2 | 7 |
| 374 | `TableExportView.table_picker_form` | `orga/views/exports.py:91-94` | 2 | 7 |
| 375 | `ExportDownloadMixin.get_async_download_filename` | `orga/views/exports.py:205-210` | 2 | 7 |
| 376 | `ReviewDashboard.can_accept_submissions` | `orga/views/review.py:102-107` | 2 | 6 |
| 377 | `BulkReview._build_row` | `orga/views/review.py:300-308` | 2 | 6 |
| 378 | `SpeakerDetail.mails` | `orga/views/speaker.py:162-170` | 2 | 7 |
| 379 | `SpeakerInvite.get_object` | `orga/views/speaker.py:276-280` | 2 | 7 |
| 380 | `SubmissionDelete.action_object_name` | `orga/views/submission.py:331-334` | 2 | 7 |
| 381 | `UserForm.__init__` | `person/interfaces/forms/auth.py:281-303` | 2 | 13 |
| 382 | `SpeakerProfileForm.clean_locale` | `person/interfaces/forms/profile.py:155-156` | 2 | 13 |
| 383 | `ProfilePictureMixin.avatar_url` | `person/models/picture.py:42-50` | 2 | 13 |
| 384 | `validate_username` | `person/models/user.py:63-69` | 2 | 13 |
| 385 | `User.get_initials` | `person/models/user.py:204-205` | 2 | 13 |
| 386 | `active_schedule_pks` | `schedule/domain/room.py:35-39` | 2 | 11 |
| 387 | `Schedule.previous_schedule` | `schedule/models/schedule.py:114-118` | 2 | 11 |
| 388 | `TalkSlot.event` | `schedule/models/slot.py:157-158` | 2 | 11 |
| 389 | `TalkSlot.frab_slug` | `schedule/models/slot.py:233-241` | 2 | 11 |
| 390 | `talks_for_event` | `submission/domain/queries/submission.py:178-185` | 2 | 16 |
| 391 | `recalculate_event_scores` | `submission/domain/review.py:47-51` | 2 | 16 |
| 392 | `propagate_default_duration` | `submission/domain/submission_type.py:9-13` | 2 | 16 |
| 393 | `question_scope_filters` | `submission/interfaces/filters.py:261-287` | 2 | 16 |
| 394 | `ResourcesFilter.filter` | `submission/interfaces/filters.py:392-396` | 2 | 16 |
| 395 | `_locale_choices` | `submission/interfaces/filters.py:406-411` | 2 | 16 |
| 396 | `CfP.tag_limits` | `submission/models/cfp.py:208-210` | 2 | 10 |
| 397 | `SubmissionType.default_duration_display` | `submission/models/type.py:87-91` | 2 | 10 |
| 398 | `reviewer_can_create_tags` | `submission/rules.py:12-17` | 2 | 10 |
| 399 | `can_be_removed` | `submission/rules.py:81-82` | 2 | 10 |
| 400 | `can_view_reviewer_names` | `submission/rules.py:114-118` | 2 | 10 |

---

## Đợt 1 (U-01 đến U-07)

Nguồn mã: repo mchienn/pretalx, đã đối chiếu md5 với `pretalx_scope.zip`. Số dòng là số dòng trong `src/pretalx/...`.
Các unit được chọn từ `reports/unit_branch_sample_400.csv`.

---

### U-01 `RequestRequire.validate_field_length`

| Mục | Nội dung |
|---|---|
| Vị trí | `src/pretalx/cfp/forms.py:184-195` (`@staticmethod`) |
| Mục đích | Kiểm tra độ dài văn bản người dùng nhập có nằm trong giới hạn ban tổ chức đặt cho trường CfP không. Đây là validator của Django gắn vào trường. |
| Đầu vào | `value: str \| None`; `min_length: int \| None`; `max_length: int \| None`; `count_in: "chars" \| "words"` (không có kiểu trong chữ ký, giá trị được truyền bởi `partial(...)` tại dòng 124–129) |
| Tiền điều kiện | `min_length ≤ max_length` khi cả hai truthy. Code không kiểm tra điều này (xem Ghi chú). |
| Đầu ra | `None` khi hợp lệ. |
| Ngoại lệ | `forms.ValidationError` khi vi phạm (dòng 195). `KeyError` khi `count_in` không thuộc `{"chars","words"}` và hàm đi vào nhánh tạo thông báo lỗi, khi đó `get_help_text` hoặc tra cứu `errors[count_in]` có thể ném `KeyError` (dòng 187–194). Nếu giá trị không vi phạm giới hạn, validator trả về bình thường dù `count_in` lạ; trong trường hợp này `count_length()` hiện cũng dùng nhánh đếm từ. |
| Tác dụng phụ | Không. |
| Quy tắc nghiệp vụ | **R1.** Độ dài được đếm bằng `count_length(value, count_in)` (dòng 185). **R2.** Lỗi khi `min_length` truthy và `min_length > length`, hoặc `max_length` truthy và `max_length < length` (dòng 186). Giá trị 0 coi như không có giới hạn. **R3.** Thông điệp = câu hướng dẫn từ `get_help_text("", min, max, count_in)` (dòng 187–189) + " " + "You wrote N characters." hoặc "You wrote N words." (dòng 190–194). **R4.** Giới hạn đúng bằng biên là hợp lệ (so sánh nghiêm ngặt). |
| Trường hợp biên | `len = min` và `len = max` không lỗi; `len = min-1` và `len = max+1` lỗi. `value = None` đếm là 0. Chuỗi chỉ có khoảng trắng đếm là 0. |
| Phụ thuộc | `count_length`, `get_help_text`, `forms.ValidationError`. |

**Ghi chú.**
- Quy tắc đếm thực tế: `count_length` đổi `\r\n` thành `\n`, bỏ whitespace đầu/cuối; chế độ `"chars"` dùng `len()` trên chuỗi Unicode đã chuẩn hóa ký tự xuống dòng, nên ký tự Unicode là code point và xuống dòng đếm một ký tự. Chế độ `"words"` dùng các token được tách bởi whitespace (`\S+`) rồi chỉ đếm token có ít nhất một ký tự thỏa biểu thức alphanumeric Unicode (dấu câu/từ chỉ chứa `_` không được đếm).
- Nếu `min_length > max_length`, hàm vẫn chạy và sẽ luôn báo lỗi với mọi giá trị không rỗng. Đây là tiền điều kiện chưa được kiểm tra (thông điệp lấy từ `get_help_text`, xem U-02).
- `count_in` không hợp lệ không làm `count_length` ném `KeyError`; nó đi vào nhánh đếm từ. `KeyError` chỉ xuất hiện ở nhánh vi phạm giới hạn, khi tạo thông báo bằng `get_help_text` hoặc tra cứu mapping `"chars"`/`"words"`.

---

### U-02 `RequestRequire.get_help_text`

| Mục | Nội dung |
|---|---|
| Vị trí | `src/pretalx/cfp/forms.py:161-181` (`@staticmethod`) |
| Mục đích | Sinh câu hướng dẫn độ dài hiển thị cho người dùng, ví dụ "Please write between 2 and 5 characters.", ghép sau một đoạn văn bản có sẵn. |
| Đầu vào | `text` (chuỗi tiền tố hoặc rỗng, có thể là `None`); `min_length`, `max_length`: int hoặc `None`; `count_in`: mặc định `"chars"`. |
| Tiền điều kiện | `count_in ∈ {"chars","words"}` khi có ít nhất một giới hạn truthy. |
| Đầu ra | Chuỗi đã `strip()` (dòng 181). Khi không có giới hạn, trả về `text` nguyên trạng (dòng 163), kể cả `None`. |
| Ngoại lệ | `KeyError` khi có giới hạn và `count_in` lạ (dòng 178). |
| Tác dụng phụ | Không. |
| Quy tắc nghiệp vụ | **R1.** Nếu cả `min_length` và `max_length` đều falsy: trả về `text` (dòng 162–163). **R2.** Nếu `text` truthy, thêm một dấu cách vào sau (dòng 164). **R3.** Khóa thông điệp = `"min"` nếu min truthy, cộng `"max"` nếu max truthy, cộng `count_in` (dòng 177–180). Có 6 thông điệp: minmax/min/max × chars/words. **R4.** Trả về `(text + message).strip()` (dòng 181). |
| Trường hợp biên | `min=0`, `max=0` được coi như không có giới hạn (trả về sớm). `min=2`, `max=None` dùng thông điệp "at least". `text=None` và không có giới hạn trả về `None`. |
| Phụ thuộc | `gettext_lazy`. |

---

### U-03 `RequestRequire.validate_tag_count`

| Mục | Nội dung |
|---|---|
| Vị trí | `src/pretalx/cfp/forms.py:218-225` (`@staticmethod`) |
| Mục đích | Kiểm tra số thẻ (tag) người dùng chọn có nằm trong giới hạn ban tổ chức đặt cho trường `tags`. |
| Đầu vào | `value`: danh sách, queryset hoặc `None`; `min_number`, `max_number`: int hoặc `None`. |
| Tiền điều kiện | `min_number ≤ max_number` khi cả hai truthy (không được kiểm trong code). |
| Đầu ra | `None` khi hợp lệ. |
| Ngoại lệ | `forms.ValidationError`. |
| Tác dụng phụ | `len(value)` đánh giá queryset nếu `value` là queryset. |
| Quy tắc nghiệp vụ | **R1.** `count = len(value)` nếu `value` truthy, ngược lại `0` (dòng 219). **R2.** Lỗi khi `min_number` truthy và `min_number > count`, hoặc `max_number` truthy và `max_number < count` (dòng 220). **R3.** Thông điệp = câu từ `get_tag_help_text("", min, max)` (dòng 221) + " You selected N tags." (dòng 222–224). **R4.** Giới hạn đúng bằng biên là hợp lệ. Giá trị 0 coi như không có giới hạn. |
| Trường hợp biên | `value=None` → `count=0`; `min=1` gây lỗi. `count = min` và `count = max` hợp lệ. `min=0` không gây lỗi ở phía min. |
| Phụ thuộc | `get_tag_help_text`. |

---

### U-04 `RequestRequire.get_tag_help_text`

| Mục | Nội dung |
|---|---|
| Vị trí | `src/pretalx/cfp/forms.py:198-215` (`@staticmethod`) |
| Mục đích | Sinh câu hướng dẫn số thẻ, ví dụ "Please select between 1 and 3 tags.". |
| Đầu vào | `text`; `min_number`, `max_number`: int hoặc `None`. |
| Tiền điều kiện | Không kiểm tra. Mong đợi `min_number ≤ max_number`. |
| Đầu ra | Chuỗi đã `strip()`, hoặc `text` nguyên trạng khi không có giới hạn (dòng 199–200). |
| Ngoại lệ | Không. |
| Tác dụng phụ | Không. |
| Quy tắc nghiệp vụ | **R1.** Không có giới hạn truthy: trả về `text` (dòng 199–200). **R2.** `text` truthy thì thêm dấu cách (dòng 201). **R3.** Cả hai đặt và bằng nhau: "exactly {count} tags" (dòng 203–206). **R4.** Cả hai đặt và khác nhau: "between {min} and {max} tags" (dòng 207–210). **R5.** Chỉ min: "at least {min} tags" (dòng 211–212). **R6.** Chỉ max: "at most {max} tags" (dòng 213–214). |
| Trường hợp biên | `min == max` dùng "exactly". `min = 0` không tính là có giới hạn. `min > max` không báo lỗi và tạo ra câu vô nghĩa "between 5 and 2 tags" (xem Ghi chú). |

**Ghi chú.** Thiếu kiểm tra `min ≤ max`, như đã nêu cho U-01. Unit này không có số `#` trong mẫu 400 (giống U-07); đặc tả để đối chiếu.

---

### U-05 `CfPFormMixin._update_cfp_texts`

| Mục | Nội dung |
|---|---|
| Vị trí | `src/pretalx/cfp/forms.py:77-90` |
| Mục đích | Áp nhãn và help text do ban tổ chức cấu hình vào một trường của form CfP. |
| Đầu vào | `field_name: str`. Dùng `self.fields` và `self.field_configuration` (dict khóa → cấu hình, được tạo trong `__init__`). |
| Tiền điều kiện | `self.field_configuration` là dict (dòng 56–59) hoặc `None`. |
| Đầu ra | Không (`None`). |
| Ngoại lệ | Không trong hàm. `rich_text` có thể ném lỗi nếu đầu vào không hợp lệ (không kiểm chứng được từ ZIP). |
| Tác dụng phụ | Đặt `field.original_help_text`; có thể đặt `field.help_text` và `field.label`. |
| Quy tắc nghiệp vụ | **R1.** Không có trường hoặc không có cấu hình: thoát (dòng 78–80). **R2.** `original_help_text` lấy từ `help_text` của cấu hình, mặc định `""` (dòng 81–82). **R3.** Nếu `original_help_text` không rỗng: `help_text = rich_text(original + " " + added_help_text)` (dòng 83–88). **R4.** Nếu rỗng: `help_text` giữ nguyên (xem Ghi chú). **R5.** Nếu cấu hình có `label` không rỗng: ghi đè `label` (dòng 89–90). |
| Trường hợp biên | Không có `label` thì giữ nhãn gốc. `label=""` không ghi đè. `added_help_text` chưa được gán (khi chạy riêng mixin) được lấy bằng `getattr(..., "")`. |

**Ghi chú.** Khi cấu hình không có `help_text`, `original_help_text` được đặt là `""` nhưng `help_text` của Django vẫn giữ nguyên. Cần xác nhận đây là chủ ý.

---

### U-06 `validate_slot_within_event`

| Mục | Nội dung |
|---|---|
| Vị trí | `src/pretalx/schedule/validators/slot.py:8-14` |
| Mục đích | Kiểm tra một thời điểm lịch trình nằm trong khoảng thời gian của sự kiện. |
| Đầu vào | `value: datetime \| None` (vị trí); `event` (chỉ truyền bằng từ khóa), có `datetime_from` và `datetime_to`, mỗi cái có thể `None`. |
| Tiền điều kiện | Cùng loại aware hoặc naive khi so sánh. Code không kiểm tra điều này (xem Ghi chú). |
| Đầu ra | `None` khi hợp lệ. |
| Ngoại lệ | `ValidationError` khi ngoài khoảng. `TypeError` khi lẫn aware và naive (không được bảo vệ). |
| Tác dụng phụ | Không. |
| Quy tắc nghiệp vụ | **R1.** `value` hoặc `event` falsy: thoát, không lỗi (dòng 9–10). **R2.** `datetime_from` có giá trị và `value < datetime_from`: lỗi "Scheduled times cannot be before the event starts." (dòng 11–12). **R3.** `datetime_to` có giá trị và `value > datetime_to`: lỗi "Scheduled times cannot be after the event ends." (dòng 13–14). **R4.** `value` đúng bằng biên là hợp lệ. **R5.** Biên `None` bị bỏ qua. |
| Trường hợp biên | `value = from - 1 giây` lỗi; `value = from` không lỗi; `value = to` không lỗi; `value = to + 1 giây` lỗi. `datetime_from = None` hoặc `datetime_to = None` bỏ qua một phía. |

**Ghi chú.** Hàm chỉ kiểm tra một thời điểm. Mã nguồn có hai nhóm phía gọi:
- `TalkSlot.clean()` gọi validator tại `schedule/models/slot.py:144`.
- `SubmissionOrgaForm.clean_start()` gọi validator tại `submission/interfaces/forms/submission.py:466`; `SubmissionOrgaForm.clean_end()` gọi tại `submission/interfaces/forms/submission.py:471`.
Nhờ vậy phía gọi thường kiểm tra cả hai mốc.

---

### U-07 `validate_slot_time_range`

*Lưu ý: unit này không nằm trong mẫu 400 (`CC = 4`). Đặc tả để đối chiếu.*

| Mục | Nội dung |
|---|---|
| Vị trí | `src/pretalx/schedule/validators/slot.py:17-19` |
| Mục đích | Đảm bảo thời điểm kết thúc không đứng trước thời điểm bắt đầu. |
| Đầu vào | `start`, `end`: `datetime \| None` (chỉ từ khóa). |
| Tiền điều kiện | Cùng loại aware hoặc naive khi cả hai có giá trị. |
| Đầu ra | `None` khi hợp lệ. |
| Ngoại lệ | `ValidationError` khi `start > end`. `TypeError` khi lẫn aware và naive. |
| Quy tắc nghiệp vụ | **R1.** `start` hoặc `end` falsy: không kiểm tra (dòng 18). **R2.** `start > end`: lỗi "The end time has to be after the start time." (dòng 18–19). **R3.** `start == end` được chấp nhận (mã không báo lỗi), nhưng thông điệp lại ngụ ý là lỗi. Cần quyết định sản phẩm. |
| Trường hợp biên | Cả hai `None`: hợp lệ. `start = end`: hợp lệ theo mã. |

## Đợt 2 — nhóm CfP (16 unit trong mẫu 400)

Nguồn mã: repo mchienn/pretalx (`src/pretalx/...`). Số `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Số dòng là dòng trong file mã. Bản này đã sửa theo kết quả đối chiếu với mã nguồn.

---

### #9 `SubmitWizard.dispatch` — `src/pretalx/cfp/views/wizard.py:51-112` (CC 25)

- **Mục đích:** Định tuyến một yêu cầu tới đúng bước của quy trình nộp bài CfP, kiểm tra điều kiện được phép nộp và xử lý lưu nháp.
- **Decorator:** `@transaction.atomic` (dòng 50).
- **Đầu vào:** `request` (có `event`, `user`, `method`, `GET`, `POST`); `kwargs["step"]` là định danh bước.
- **Tiền điều kiện:** `request.event.cfp_flow` đã được dựng; có `request.user`.
- **Đầu ra:** `HttpResponse` (từ `handler` hoặc `result`), hoặc `redirect`, hoặc kết quả của `self.done(...)`.
- **Ngoại lệ:** `Http404` khi `step` sau vòng lặp có `is_before` (dòng 79–80). Điều này xảy ra khi bước yêu cầu không nằm trong các bước áp dụng được và phần tử cuối của `cfp_flow.steps` là bước áp dụng được (xem R5).
- **Quy tắc nghiệp vụ:**
  - **R1.** Nếu có `access_code` trong GET và mã hợp lệ (`is_valid`), gắn vào `request.access_code`; ngược lại để `None` (dòng 54–59).
  - **R2.** Nếu không có mã hợp lệ và CfP không mở không cần mã: báo "Proposals are closed" và chuyển về `cfp:event.start` (dòng 60–67).
  - **R3.** Nếu `submission_limit_message` trả về nội dung: báo lỗi và chuyển về danh sách bài của người dùng (dòng 68–70).
  - **R4.** Duyệt các bước áp dụng được. Bước nào trước bước đích thì đánh dấu `is_before` và lưu `resolved_url`. Dừng khi gặp bước có định danh bằng `kwargs["step"]` (dòng 72–78).
  - **R5.** Sau vòng lặp, nếu `step` có `is_before` thì trả 404 (dòng 79–80). Biến `step` là phần tử cuối đã duyệt của `cfp_flow.steps`, là danh sách đầy đủ, kể cả bước không áp dụng được (dòng 72). Khi bước đích không nằm trong các bước áp dụng được, vòng lặp chạy hết danh sách. Nếu phần tử cuối là bước áp dụng được thì nó đã bị đánh dấu `is_before` (dòng 77) và có 404. Nếu phần tử cuối là bước không áp dụng được thì nó bị `continue` ở dòng 73–74 và chưa được đánh dấu, nên không có 404.
  - **R6.** Gọi phương thức HTTP tương ứng của bước (`get`/`post`); nếu bước không có phương thức đó thì dùng `http_method_not_allowed` (dòng 81–82).
  - **R7.** POST có `action=draft`, hoặc bước `user` với `?draft=1`: nếu bước chưa hoàn thành (form lỗi) thì trả lại `result`; nếu hợp lệ thì gọi `done(draft=True)` với danh sách bước gồm: các bước đánh dấu `is_before`, bước đích, và bước `user` (dòng 84–105). Bước `user` được đưa vào danh sách ngay cả khi không phải bước đích.
  - **R8.** GET, hoặc bước còn bước áp dụng tiếp theo, hoặc bước chưa hoàn thành: trả `result`, kèm CSP nếu bước có cập nhật (dòng 106–111).
  - **R9.** Các trường hợp còn lại: gọi `self.done(request)` (dòng 112).
- **Trường hợp biên:**
  - Bước đích không có trong các bước áp dụng được, và phần tử cuối của `cfp_flow.steps` là bước áp dụng được → 404 (R5).
  - Bước đích không áp dụng được và phần tử cuối của `cfp_flow.steps` cũng không áp dụng được: không có 404, `handler` lấy từ chính phần tử cuối đó, không phải bước đích. Cần kiểm chứng bằng test.
  - `cfp_flow.steps` rỗng: `step` là `None` (dòng 71), `getattr(step, "is_before", False)` là `False`, nên không có 404 và `handler` là `http_method_not_allowed`. Trường hợp này chưa kiểm chứng ở tầng gọi.
  - Nháp ở bước `user` không có `?draft=1` đi theo nhánh thường.
- **Phụ thuộc:** `request.event.cfp_flow.steps`, `submission_limit_message`, `messages`, `redirect`, `reverse`, `Http404`.

---

### #26 `InfoStep.done` — `src/pretalx/cfp/flow/steps.py:218-287` (CC 18)

- **Mục đích:** Lưu bước thông tin bài nói: tạo mới bài hoặc cập nhật bài đã có, lưu tài nguyên đính kèm rồi hiển thị thông báo phù hợp.
- **Đầu vào:** `request`; `draft: bool = False`.
- **Tiền điều kiện:** `get_form(from_storage=True)` đọc được dữ liệu đã lưu trong session.
- **Đầu ra:** `None` (gán `request.submission`, dòng 287).
- **Ngoại lệ:** không có `raise` trực tiếp.
- **Tác dụng phụ:** tạo hoặc sửa `Submission`, gửi thư (qua `create_submission` / `submit_draft`), xóa hoặc lưu `Resource`, gửi thông báo `messages`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nếu có `access_code` trên request, gắn vào `form.instance.access_code`. Việc tiêu thụ mã được hoãn sang `create_submission` / `submit_draft` để bản nháp không dùng mã (dòng 223–226).
  - **R2.** Gọi `form.is_valid()` ở dòng 221 nhưng không dùng kết quả. Hàm giả định dữ liệu trong phiên đã hợp lệ từ các bước trước. Hành vi khi form không hợp lệ chưa được kiểm chứng: nếu form là `ModelForm`, `form.save()` ném `ValueError` khi form có lỗi.
  - **R3.** Bài mới (`_state.adding`): gán sự kiện, trạng thái `DRAFT` nếu `draft` ngược lại `SUBMITTED`, rồi tạo bài bằng `create_submission` với người nộp là người dùng hiện tại. Thư khởi tạo chỉ gửi khi không phải nháp (dòng 228–242).
  - **R4.** Bài đã có: lưu form (dòng 244). Nếu không phải nháp và bài đang là `DRAFT` thì gọi `submit_draft`; ngược lại gọi `apply_invite_addresses` (dòng 245–249).
  - **R5.** Nếu tài nguyên được bật: với mỗi form tài nguyên trong formset hợp lệ: nếu `DELETE` và form có `pk` thì xóa (dòng 257–259); nếu có thay đổi thì lưu (dòng 260–266). Bài mới phải được gắn trước khi lưu tài nguyên (dòng 251–266).
  - **R6.** Thông báo thành công: mặc định là "Congratulations…" (dòng 268–271). Nếu email người dùng chưa xác minh: nháp là "Your draft has been saved. Confirm…", bài nộp là "…Confirm your email address…" (dòng 272–280).
  - **R7.** Email không ở trạng thái UNVERIFIED và `draft` đúng: "Your draft was saved…" (dòng 281–284). Nhánh này là `elif draft:` nằm sau nhánh kiểm tra `UNVERIFIED`, nên điều kiện thực là "không phải UNVERIFIED" kèm cờ `draft`.
- **Trường hợp biên:** bài mới với `draft=True` không gửi thư; email chưa xác minh chọn thông báo theo `draft`; hành vi với form không hợp lệ chưa được kiểm chứng (R2).
- **Phụ thuộc:** `create_submission`, `submit_draft`, `apply_invite_addresses`, `get_resource_formset`, `EmailVerificationState`.

---

### #29 `SubmissionsEditView.form_valid` — `src/pretalx/cfp/views/user.py:582-630` (CC 17)

- **Mục đích:** Lưu bài đã chỉnh sửa của người nộp, ghi nhật ký thay đổi khi có khác biệt, và xử lý yêu cầu chuyển nháp thành bài nộp.
- **Decorator:** `@transaction.atomic` (dòng 581).
- **Đầu vào:** `form` (form bài nói đã hợp lệ).
- **Đầu ra:** `HttpResponse` (`self.get(...)` khi formset lỗi, hoặc `redirect`).
- **Quy tắc nghiệp vụ:**
  - **R1.** Formset có mặt nhưng không hợp lệ: render lại trang bằng `self.get` (dòng 583–584).
  - **R2.** Lưu trạng thái cũ (dữ liệu bài và câu trả lời) trước khi lưu (dòng 586–590).
  - **R3.** Lưu form, câu trả lời, formset (dòng 592–594).
  - **R4.** Điều kiện ghi nhật ký (dòng 596–600): bài không ở trạng thái `DRAFT`, `not form.instance._state.adding`, và có thay đổi ở form, câu trả lời hoặc formset. Khi đó áp dụng `apply_field_changes` và ghi nhật ký `pretalx.submission.update` với dữ liệu cũ và mới.
  - **R5.** Vế `not form.instance._state.adding` nằm sau `form.save()` (dòng 592). Theo Django, `_state.adding` là `False` sau khi lưu, nên vế này gần như luôn đúng ở thời điểm này và không phân biệt được bài mới với bài đã có. Cần xác nhận bằng test.
  - **R6.** Bài đang là `DRAFT` và `action == "dedraft"`: nếu đã có thông báo giới hạn nộp thì báo lưu thành công và báo lỗi giới hạn rồi quay về bài của người dùng (dòng 614–621). Ngược lại chuyển tới trang khởi động lại CfP với mã bài, kèm `access_code` nếu có (dòng 622–628).
  - **R7.** Các trường hợp còn lại: báo lưu thành công và chuyển về trang bài của người dùng (dòng 629–630).
- **Trường hợp biên:** bài nháp không đổi gì với `action` khác `dedraft` vẫn rơi vào R7.

---

### #40 `SubmitWizard.done` — `src/pretalx/cfp/views/wizard.py:114-161` (CC 16)

- **Mục đích:** Hoàn tất quy trình nộp bài: kiểm tra trùng lặp, kiểm tra từng bước còn thiếu, khóa đồng thời rồi lưu kết quả từng bước.
- **Đầu vào:** `request`; `draft: bool = False`; `steps` (danh sách bước, mặc định toàn bộ `cfp_flow.steps`).
- **Đầu ra:** `redirect` (tới bước còn thiếu, hoặc tới danh sách bài). Hàm không trả về bài nộp.
- **Ngoại lệ:** ném lại mọi `Exception` khi lưu, sau khi xóa khóa (dòng 156–158).
- **Quy tắc nghiệp vụ:**
  - **R1.** Nếu session có `code`, người dùng đã đăng nhập và đã có bài không phải nháp với mã đó: chuyển tới danh sách bài để tránh nộp trùng (dòng 115–126).
  - **R2.** Với mỗi bước áp dụng được: nếu chưa hoàn thành thì chuyển đến bước đó (kèm `draft=1` nếu là nháp); các bước hoàn thành được ghi vào `valid_steps` (dòng 131–136).
  - **R3.** Nếu không phải nháp: đặt khóa `cfp_submit:<session>:<tmpid>` trong 60 giây. Nếu không đặt được (đang có lượt nộp khác) thì chuyển tới danh sách bài (dòng 138–142).
  - **R4.** Gọi `done` của bước `user`. Nếu không phải nháp và vượt giới hạn nộp thì xóa khóa, báo lỗi, chuyển thành nháp (dòng 146–152).
  - **R5.** Gọi `done(draft=draft)` cho các bước đã hoàn thành, trừ bước `user` (dòng 153–155).
  - **R6.** Lỗi khi lưu: xóa khóa rồi ném lại (dòng 156–158).
  - **R7.** Thành công: lưu mã bài vào session và chuyển tới danh sách bài (dòng 159–161).
- **Trường hợp biên:** khi `draft=True` không đặt khóa, nên không bị chặn bởi lượt nộp khác.

---

### #69 `ProfileView.post` — `src/pretalx/cfp/views/user.py:141-199` (CC 12)

- **Mục đích:** Xử lý các form trên trang hồ sơ: hủy đổi email, thông tin đăng nhập, hồ sơ diễn giả, và câu hỏi tùy chỉnh. Ghi nhật ký khi có thay đổi.
- **Decorator:** `@transaction.atomic` (dòng 140).
- **Đầu ra:** `redirect` tới trang hồ sơ, hoặc `super().get(...)` khi không có form nào được gửi.
- **Quy tắc nghiệp vụ:** bốn nhánh, kiểm tra theo thứ tự.
  - **R1.** `form == "cancel_email_change"`: hủy yêu cầu đổi email, báo thành công, chuyển về trang hồ sơ (dòng 142–145).
  - **R2.** Form đăng nhập được gửi và hợp lệ: lưu. Nếu đã yêu cầu đổi email thì báo đã gửi xác nhận. Nếu `contact_email` thay đổi thì ghi nhật ký với dữ liệu hồ sơ trước và sau (dòng 146–166).
  - **R3.** Form hồ sơ hợp lệ: lưu. Nếu có thay đổi thì ghi nhật ký (dòng 167–182).
  - **R4.** Form câu hỏi hợp lệ: lưu. Nếu có thay đổi thì ghi nhật ký với câu trả lời trước và sau (dòng 183–194).
  - **R5.** Không form nào hợp lệ: `super().get(...)` (dòng 195–196).
  - **R6.** Các nhánh có lưu: báo "saved" và chuyển về trang hồ sơ (dòng 198–199).
- **Trường hợp biên:** thay đổi không liên quan đến `contact_email` không ghi nhật ký ở R2.

---

### #128 `CfPFlow.__init__` — `src/pretalx/cfp/flow/flow.py:45-65` (CC 8)

- **Mục đích:** Dựng danh sách bước CfP của một sự kiện: bước mặc định cộng bước do plugin đăng ký, sắp theo ưu tiên, rồi nối thành danh sách liên kết.
- **Đầu vào:** `event`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy cấu hình `flow` từ `event.cfp.settings` và chuẩn hóa qua `get_config` (dòng 46–48).
  - **R2.** Khởi tạo các bước mặc định (dòng 50).
  - **R3.** Gửi tín hiệu `cfp_steps`. Phản hồi là exception thì ghi cảnh báo và bỏ qua. Phản hồi hợp lệ thì thêm các lớp bước (dòng 51–55).
  - **R4.** Sắp các bước theo `priority` (dòng 56).
  - **R5.** Lập `steps_dict` theo định danh, giữ thứ tự (dòng 57–59).
  - **R6.** Nối các bước thành danh sách liên kết `_previous` / `_next` (dòng 60–65).
- **Trường hợp biên:** plugin lỗi không làm hỏng việc dựng flow (R3). Bước trùng định danh: bước sau ghi đè trong `steps_dict` (dòng 59).

---

### #129 `CfPFlow.update_field_config` — `src/pretalx/cfp/flow/flow.py:149-168` (CC 8)

- **Mục đích:** Cập nhật nhãn và help text của một trường trong cấu hình bước CfP, hoặc thêm mới cấu hình trường nếu chưa có.
- **Đầu vào:** `step_id`, `field_key`, `label=None`, `help_text=None`.
- **Tác dụng phụ:** ghi cấu hình qua `save_config`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Sao chép cấu hình bằng `self.config.copy()` và đảm bảo bước `step_id` tồn tại (dòng 150–151).
  - **R2.** Tìm cấu hình trường theo `key` (dòng 153).
  - **R3.** Trường đã có: chỉ ghi `label` nếu truthy, chỉ ghi `help_text` nếu truthy (dòng 155–159). Giá trị rỗng không xóa giá trị cũ.
  - **R4.** Trường chưa có: tạo cấu hình mới với `key`, thêm `label` và `help_text` nếu truthy, rồi nối vào danh sách (dòng 160–166).
  - **R5.** Lưu cấu hình (dòng 168).
- **Trường hợp biên:** `label=""` trên trường có sẵn không thay đổi nhãn.
- **Ghi chú:** `.copy()` chỉ sao chép nông. Các dict lồng bên trong (ví dụ `config["steps"][step_id]`) vẫn là đối tượng chung với `self.config`. Sửa phần lồng bên trong vẫn làm đổi `self.config`, dù hàm có sao chép.

---

### #130 `LocaleSet.get` — `src/pretalx/cfp/views/locale.py:17-42` (CC 8)

- **Mục đích:** Đổi ngôn ngữ giao diện: lưu vào người dùng và hồ sơ diễn giả, đặt cookie ngôn ngữ, rồi chuyển về trang trước.
- **Đầu vào:** `request` với tham số `locale` trong GET.
- **Đầu ra:** `HttpResponseRedirect` tới `next` hoặc `/`.
- **Tác dụng phụ:** lưu `user.locale`; lưu `profile.locale` nếu có hồ sơ diễn giả; đặt cookie có hạn 10 năm.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chuyển hướng về `next` (bỏ tham số `locale`), mặc định `/` (dòng 18).
  - **R2.** Chỉ xử lý khi `locale` nằm trong `settings.LANGUAGES` (dòng 20–21). Giá trị khác bị bỏ qua.
  - **R3.** Người dùng đã đăng nhập: lưu `locale` vào user. Nếu sự kiện có hồ sơ diễn giả thì lưu `locale` vào hồ sơ (dòng 22–28).
  - **R4.** Đặt cookie ngôn ngữ với hạn 10 năm; dùng `datetime.now(UTC)` nếu có, nếu không thì `utcnow()` (dòng 30–41).
- **Trường hợp biên:** locale không hợp lệ: không lưu, không đặt cookie, vẫn chuyển hướng.

---

### #202 `ProfileStep.set_data` — `src/pretalx/cfp/flow/steps.py:427-438` (CC 5)

- **Mục đích:** Lưu hành động ảnh đại diện (`avatar_action`) vào session để widget dựng lại đúng trạng thái khi form được tạo lại.
- **Đầu vào:** `data`.
- **Tác dụng phụ:** ghi `cfp_session["data"][identifier]["avatar_action"]`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi `super().set_data(data)` (dòng 428).
  - **R2.** Chỉ xử lý khi request có và là POST (dòng 433).
  - **R3.** Chỉ lưu khi `avatar_action` có giá trị và khác `"keep"` (dòng 434–435). `keep` không cần lưu.
- **Trường hợp biên:** không có `avatar_action` trong POST: không lưu.

---

### #227 `InfoStep.get_form_initial` — `src/pretalx/cfp/flow/steps.py:65-75` (CC 4)

- **Mục đích:** Điền giá trị ban đầu cho `submission_type` và `track` từ tham số URL.
- **Đầu vào:** GET của request (`submission_type`, `track`).
- **Đầu ra:** dict giá trị ban đầu.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi trường trong (`submission_type`, `track`): nếu có tham số thì lấy phần trước dấu `-` và chuyển thành số nguyên (dòng 68–71).
  - **R2.** Tìm đối tượng cùng sự kiện với `pk` đó; nếu có thì đưa vào kết quả (dòng 72–74).
  - **R3.** Lỗi `AttributeError`, `ValueError`, `TypeError` bị bỏ qua (dòng 70). Giá trị sai không làm lỗi trang.
- **Trường hợp biên:** `track=abc` bỏ qua. `track=5-foo` dùng `5`. `track` của sự kiện khác bị bỏ qua.

---

### #262 `TemplateFlowStep.get_context_data` — `src/pretalx/cfp/flow/base.py:113-126` (CC 3)

- **Mục đích:** Dựng ngữ cảnh cho template của bước CfP.
- **Đầu vào:** `**kwargs`.
- **Đầu ra:** dict ngữ cảnh.
- **Quy tắc nghiệp vụ:**
  - **R1.** `setdefault` các khóa `step`, `event`, `prev_url`, `next_url`, `cfp_flow` (dòng 114–125). Giá trị đã truyền vào được giữ nguyên.
  - **R2.** `cfp_flow` là danh sách các bước áp dụng được với request hiện tại (dòng 118–125).
- **Ghi chú:** `kwargs.setdefault("prev_url", self.get_prev_url(...))` và `kwargs.setdefault("next_url", self.get_next_url(...))` đều tính giá trị trước khi gọi `setdefault`. Hai hàm `get_prev_url` và `get_next_url` luôn được gọi, kể cả khi `prev_url` hoặc `next_url` đã được truyền vào.

---

### #263 `ProfileView.profile_form` — `src/pretalx/cfp/views/user.py:103-115` (CC 3)

- **Mục đích:** Tạo form hồ sơ diễn giả cho trang hồ sơ.
- **Decorator:** `@context`, `@cached_property`.
- **Đầu ra:** `SpeakerProfileForm`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form được gắn dữ liệu POST và file chỉ khi `is_form_bound(request, "profile")` đúng (dòng 104, 113–114).
  - **R2.** `read_only = not self.can_edit_speaker` (dòng 108).
  - **R3.** `field_configuration` lấy từ cấu hình bước `profile` (dòng 110–112).
  - **R4.** `with_email=False`, nên form không hiển thị email (dòng 109).

---

### #264 `SubmissionConfirmView.dispatch` — `src/pretalx/cfp/views/user.py:336-343` (CC 3)

- **Mục đích:** Chặn người không được phép xác nhận bài nộp.
- **Quy tắc nghiệp vụ:**
  - **R1.** Người dùng vô danh: chuyển tới đăng nhập (dòng 337–338).
  - **R2.** Không có quyền `submission.is_speaker_submission` trên bài: hiển thị trang lỗi xác nhận (dòng 339–342).
  - **R3.** Còn lại: chuyển cho `dispatch` của lớp cha (dòng 343).

---

### #265 `SubmissionsEditView.signup_enabled` — `src/pretalx/cfp/views/user.py:499-504` (CC 3)

- **Mục đích:** Cho biết bài có mở đăng ký khán giả trên trang chỉnh sửa hay không.
- **Decorator:** `@context`, `@cached_property`. Giá trị được cache trên đối tượng view.
- **Đầu ra:** giá trị truthy khi cả ba điều kiện đúng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Sự kiện bật feature flag `attendee_signup` (dòng 501).
  - **R2.** Bài yêu cầu đăng ký `requires_signup` (dòng 502).
  - **R3.** Trạng thái bài thuộc `SubmissionStates.accepted_states` (dòng 503).
- **Ghi chú:** hàm trả về giá trị của biểu thức `and`, không phải bool thuần.

---

### #322 `EventStartpage.access_code` — `src/pretalx/cfp/views/event.py:51-56` (CC 2)

- **Mục đích:** Tìm mã truy cập người nộp từ tham số `access_code` trên URL.
- **Decorator:** `@context`, `@cached_property`.
- **Đầu ra:** một bản ghi `SubmitterAccessCode` khớp không phân biệt hoa thường (qua `.first()`, dòng 56), hoặc `None` khi không có tham số hoặc không tìm thấy mã.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có tham số `access_code`: trả `None` (dòng 52–53, nhánh `if code:` không đúng).
  - **R2.** Có tham số: lọc `submitter_access_codes` của sự kiện hiện tại theo `code__iexact`, lấy bản ghi đầu tiên (dòng 54–56).
  - **R3.** Có tham số nhưng không có mã nào khớp: trả `None`, vì `.first()` trả `None` khi queryset rỗng.
- **Trường hợp biên:** mã khớp không phân biệt hoa thường. Nếu có nhiều mã khớp, chỉ trả mã đầu tiên theo thứ tự mặc định của queryset.

---

### #323 `DeleteAccountView.post` — `src/pretalx/cfp/views/user.py:635-642` (CC 2)

- **Mục đích:** Xóa (vô hiệu hóa) tài khoản người dùng khi xác nhận rõ ràng.
- **Đầu vào:** `request`, `event`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `really` trong POST: vô hiệu hóa tài khoản, đăng xuất, báo thành công, chuyển về trang gốc của sự kiện (dòng 636–640).
  - **R2.** Không có `really`: báo lỗi yêu cầu tick hộp xác nhận, chuyển về trang tài khoản với `?really` (dòng 641–642).
- **Tác dụng phụ:** `deactivate_user` vô hiệu hóa tài khoản; `logout` xóa session.

## Đợt 3 — `common/tables/table.py` (13 unit trong mẫu 400)

Nguồn mã: `src/pretalx/common/tables/table.py` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #33 `PretalxTable._apply_ordering` — dòng 435-501 (CC 17)

- **Mục đích:** Áp dụng sắp xếp nhiều cột lên queryset trong một lần `order_by`, xử lý được cả cột dựa trên hàm (`FunctionOrderMixin`) và cột có sắp xếp tùy chỉnh. Lý do: `django_tables2` dừng xử lý các cột sau khi gặp cột đã sửa queryset.
- **Đầu vào:** `queryset`; `ordering`: danh sách trường, có tiền tố `-` cho giảm dần.
- **Đầu ra:** queryset đã sắp xếp (hoặc nguyên trạng nếu không có thứ tự).
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `ordering`: trả queryset nguyên trạng (dòng 453–454).
  - **R2.** Với mỗi trường: tách tiền tố `-`; bỏ qua nếu tên cột không có trong `self.columns` (dòng 457–461).
  - **R3.** Cột có `apply_function_ordering` và `order_function_lookup`: áp dụng annotation và thêm khóa sắp xếp (dòng 467–474).
  - **R4.** Cột có `apply_custom_ordering`: dùng hàm riêng của cột (dòng 476–480).
  - **R5.** Cột có `order_by` của `django_tables2`: với mỗi accessor, đổi chiều theo `descending` (thêm hoặc bỏ `-`) (dòng 481–489).
  - **R6.** Cột không có các trường trên nhưng là trường của model: thêm trực tiếp, có `-` nếu giảm dần (dòng 490–492).
  - **R7.** Cột không sắp xếp được thì bỏ qua (dòng 493).
  - **R8.** Nếu có khóa sắp xếp: thêm `pk` làm khóa phụ rồi gọi `order_by` một lần (dòng 495–499).
- **Trường hợp biên:** tên cột không tồn tại bị bỏ qua. Danh sách sau khi lọc rỗng thì queryset không đổi.

---

### #90 `PretalxTable.order_by` (setter) — dòng 306-335 (CC 11)

- **Mục đích:** Ghi đè setter `order_by` để không cho `django_tables2` sắp xếp lại khi đã áp dụng thứ tự tùy chỉnh.
- **Đầu vào:** `value`: chuỗi (tách bằng dấu phẩy), danh sách, hoặc `None`.
- **Tác dụng phụ:** đặt `self._order_by`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nếu `_ordering_applied` là đúng: chỉ cập nhật hiển thị (dòng 314–332).
    - Chuẩn hóa `value` thành danh sách, tách chuỗi theo dấu phẩy (dòng 316–317).
    - Chỉ giữ alias có tên cột tồn tại và `orderable` (dòng 318–322).
    - Nếu chỉ còn một cột chính và có từ hai mức trở lên trước đó: giữ các mức thấp hơn không trùng tên cột, rồi cắt còn `MAX_SORT_LEVELS` (dòng 324–331).
    - Gán `OrderByTuple(valid)` (dòng 332).
  - **R2.** Nếu chưa áp dụng: gọi setter của lớp cha (dòng 333–335).
- **Trường hợp biên:** `value=None` cho danh sách rỗng. Tên cột không hợp lệ bị loại. Số mức sắp xếp không vượt `MAX_SORT_LEVELS`.

---

### #91 `PretalxTable._set_columns` — dòng 385-413 (CC 11)

- **Mục đích:** Chọn cột hiển thị và thứ tự cột theo danh sách người dùng chọn, cộng với các cột bắt buộc.
- **Đầu vào:** `selected_columns`: danh sách tên cột.
- **Tác dụng phụ:** bật hoặc tắt cột, đặt `self.sequence`, xóa cache `export_columns`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Cột hợp lệ là cột có tên trong bảng, và (khi xuất hoặc cột không chỉ dành cho xuất) (dòng 387–392).
  - **R2.** Cột hiển thị = cột hợp lệ đã chọn cộng với `exempt_columns` (dòng 393).
  - **R3.** Hiện hoặc ẩn từng cột theo danh sách hiển thị (dòng 395–399).
  - **R4.** Thứ tự: cột đã chọn trước, các cột còn lại sau (dòng 402–405).
  - **R5.** `pk` luôn đứng đầu (dòng 407–409).
  - **R6.** `actions` luôn đứng cuối (dòng 410–412).
  - **R7.** Xóa cache `export_columns` (dòng 413).
- **Trường hợp biên:** cột chỉ dùng cho xuất bị bỏ khi không ở chế độ xuất. Tên không tồn tại bị bỏ.

---

### #92 `PretalxTable._merge_ordering` — dòng 518-528 (CC 11)

- **Mục đích:** Gộp thứ tự mới (do người dùng nhấn tiêu đề cột) với thứ tự đã lưu.
- **Đầu vào:** `new_ordering`, `saved_ordering`: danh sách trường sắp xếp (có thể `None`).
- **Đầu ra:** danh sách đã gộp, tối đa `MAX_SORT_LEVELS` mức.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bỏ phần tử rỗng ở cả hai danh sách (dòng 522–523).
  - **R2.** Một trong hai rỗng: trả thứ tự mới (dòng 524–525).
  - **R3.** Thứ tự mới có từ hai mức trở lên, hoặc thứ tự đã lưu chỉ có một mức: trả thứ tự mới, cắt tối đa (dòng 526–527).
  - **R4.** Các trường hợp còn lại: lấy mức chính mới, giữ các mức phụ đã lưu từ mức thứ hai (dòng 528).

---

### #93 `PretalxTable.configure` — dòng 530-578 (CC 11)

- **Mục đích:** Áp cấu hình cho bảng từ request: cột khi in, thứ tự do người dùng chọn (được lưu), cột đã lưu, số dòng mỗi trang.
- **Đầu vào:** `request`.
- **Đầu ra:** `page_size` (có thể `None`).
- **Tác dụng phụ:** có thể lưu thứ tự vào `preferences`; đặt cột, thứ tự, `_order_by`, `_ordering_applied`; áp thứ tự lên `self.data.data`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Cột khi in chỉ được lấy khi có header `HX-Pretalx-Print`. Chỉ giữ tên cột có thật (dòng 536–542).
  - **R2.** Người dùng đã đăng nhập: đọc thứ tự đã lưu, cột đã lưu và số dòng mỗi trang (dòng 546–548, 561–562).
  - **R3.** Có tham số thứ tự trên URL: gộp với thứ tự đã lưu (xem `_merge_ordering`), kiểm tra hợp lệ, và lưu lại nếu còn hợp lệ (dòng 550–555).
  - **R4.** Không có tham số: kiểm tra thứ tự đã lưu còn hợp lệ không (dòng 556–559).
  - **R5.** Cột khi in ghi đè cột đã lưu (dòng 564–565).
  - **R6.** Không có cột nào: dùng cột mặc định (dòng 566).
  - **R7.** Đặt cột và nạp dữ liệu cột (dòng 567–568).
  - **R8.** Có thứ tự hợp lệ: áp lên queryset và đặt cờ `_ordering_applied` (dòng 570–576).
  - **R9.** Trả `page_size` (dòng 578).
- **Trường hợp biên:** không đăng nhập thì không có thứ tự, cột hay số dòng đã lưu. Thứ tự đã lưu có cột không còn tồn tại (ví dụ câu hỏi đã xóa) thì bị loại.

---

### #136 `QuestionColumnMixin._load_all_answers` — dòng 77-105 (CC 8)

- **Mục đích:** Nạp trước toàn bộ câu trả lời cho các cột câu hỏi trong một lần truy vấn, lưu vào `_answers_cache` để tránh truy vấn lặp.
- **Đầu ra:** không (`None`).
- **Tác dụng phụ:** đặt `_answers_cache`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy `pk` các dòng. Nếu thuộc tính dòng lỗi thì dùng `pk` của dữ liệu thô (dòng 78–84).
  - **R2.** Không có dòng nào: cache rỗng, thoát (dòng 86–88).
  - **R3.** Lấy các câu hỏi từ các cột là `QuestionColumn` (dòng 90–94).
  - **R4.** Truy vấn `Answer` lọc theo trường khóa ngoại (lấy từ `_get_answer_filter_field`) và câu hỏi, nạp kèm `question` và `options` (dòng 95–100).
  - **R5.** Lập cache hai tầng: khóa là giá trị khóa ngoại, bên trong là `question_id → answer` (dòng 101–105).
- **Trường hợp biên:** không dòng nào hoặc không có cột câu hỏi thì cache rỗng.

---

### #137 `PretalxTable.has_event_permission` — dòng 163-171 (CC 8)

- **Mục đích:** Kiểm tra người dùng có quyền trên sự kiện hiện tại cho một quyền cụ thể.
- **Đầu vào:** `permission`: chuỗi, có thể là tên đầy đủ có dấu chấm hoặc tên ngắn.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trả `False` khi thiếu quyền, thiếu sự kiện, thiếu người dùng, hoặc người dùng không có `pk` (dòng 164–165).
  - **R2.** Quyền không có dấu chấm: lấy `Meta.model`, nếu model không có `get_perm` thì trả `False`, nếu có thì đổi thành tên quyền đầy đủ (dòng 166–170).
  - **R3.** Kiểm tra `user.has_perm(permission, event)` (dòng 171).

---

### #138 `PretalxTable.as_values` — dòng 249-258 (CC 8)

- **Mục đích:** Sinh các dòng dữ liệu để xuất bảng: dòng tiêu đề, rồi từng dòng dữ liệu.
- **Đầu vào:** `exclude_columns`: tập tên cột bỏ qua.
- **Đầu ra:** generator các danh sách giá trị.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chuẩn hóa `exclude_columns` thành tập (dòng 250).
  - **R2.** Lọc cột xuất, bỏ các cột trong `exclude_columns` (dòng 251).
  - **R3.** Dòng đầu là `ID` và tiêu đề các cột (dòng 252).
  - **R4.** Với mỗi dòng: ID là `code` nếu có, nếu không thì `pk` (dòng 254–256). Các ô tiếp theo lấy từ `get_cell_value`.

---

### #186 `PretalxTable._validate_ordering` — dòng 422-433 (CC 6)

- **Mục đích:** Loại thứ tự sắp xếp không hợp lệ: cột không sắp xếp được, hoặc cột bị lặp.
- **Đầu vào:** `ordering`: danh sách trường.
- **Đầu ra:** danh sách hợp lệ, hoặc `None` nếu rỗng sau khi lọc.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có thứ tự: trả nguyên trạng (dòng 423–424).
  - **R2.** Giữ trường có tên (bỏ tiền tố `-`) thuộc danh sách sắp xếp được và chưa xuất hiện (dòng 426–432).
  - **R3.** Không còn trường nào: trả `None` (dòng 433).
- **Trường hợp biên:** cột trùng giữ lần xuất hiện đầu. `-name` và `name` coi là cùng một cột.

---

### #208 `PretalxTable._reflect_data_ordering` — dòng 277-288 (CC 5)

- **Mục đích:** Đồng bộ thứ tự sắp xếp trong queryset với tiêu đề bảng, khi thứ tự do đã áp dụng.
- **Tác dụng phụ:** đặt `self._order_by`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy thứ tự từ queryset (dòng 279–280).
  - **R2.** Thứ tự rỗng hoặc khóa cuối không phải `pk`: thoát (dòng 281–282).
  - **R3.** Lập ánh xạ alias → `order_by` của từng cột, rồi tách các đoạn thứ tự, bỏ `pk` cuối (dòng 283–288).
  - **R4.** Lỗi `StopIteration` (không có đoạn nào) bị bỏ qua (dòng 287).

---

### #209 `PretalxTable._is_model_field` — dòng 503-512 (CC 5)

- **Mục đích:** Cho biết tên trường có phải là trường thật của model của bảng để sắp xếp hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `Meta` hoặc `Meta.model`: `False` (dòng 505–506).
  - **R2.** `Meta.model._meta.get_field(name)` thành công: `True`. Ném `FieldDoesNotExist`: `False` (dòng 507–512).

---

### #233 `PretalxTable.export_columns` (cached_property) — dòng 241-247 (CC 4)

- **Mục đích:** Danh sách cột dùng cho xuất.
- **Đầu ra:** danh sách cột.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bỏ cột có `exclude_from_export` (dòng 245).
  - **R2.** Bỏ các cột `pk`, `actions`, `code` (dòng 246).

---

### #234 `PretalxTable.current_ordering` (property) — dòng 362-371 (CC 4)

- **Mục đích:** Trả thứ tự hiện tại dưới dạng danh sách `{column, direction}` cho giao diện.
- **Đầu ra:** danh sách dict. Không có thứ tự: `[]`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `order_by`: `[]` (dòng 363–364).
  - **R2.** Trường có `-` đầu: `direction = "desc"`, các trường còn lại: `"asc"` (dòng 366–370). Tên cột không có `-`.

## Đợt 4 — `common/tables/columns.py` và `export.py` (13 unit trong mẫu 400)

Nguồn mã: `src/pretalx/common/tables/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #23 `XLSXSerializer.render` — `export.py:249-331` (CC 19)

- **Mục đích:** Ghi bảng ra file Excel `.xlsx`: dòng tiêu đề in đậm, cố định dòng đầu, bộ lọc tự động, định dạng theo kiểu dữ liệu, và độ rộng cột tính theo nội dung.
- **Đầu vào:** `table` (có `export_name`, `as_values()`); `file` (đối tượng ghi được).
- **Đầu ra:** không (`None`). Ghi vào `file`.
- **Tác dụng phụ:** tạo workbook xlsxwriter, đóng workbook ở cuối (dòng 331).
- **Quy tắc nghiệp vụ:**
  - **R1.** Tạo workbook ở chế độ `constant_memory` với phông Calibri 11, căn trên, bỏ múi giờ (dòng 250–262).
  - **R2.** Đặt tiêu đề workbook là `export_name` và tác giả là `pretalx` (dòng 263–265).
  - **R3.** Một trang tính có tên lấy từ `sheet_name`. Cố định dòng 1, lặp dòng 1 khi in, in ngang, vừa một trang chiều rộng (dòng 266–271).
  - **R4.** Tạo các định dạng: đậm, ngắt dòng, ô đánh dấu (checkbox), và định dạng ngày/giờ cho `datetime`, `date`, `time` (dòng 272–285).
  - **R5.** Dòng 1 là tiêu đề, ghi đậm. Độ rộng ban đầu = độ rộng chữ tiêu đề + 16 px (dòng 287–295).
  - **R6.** Với mỗi dòng dữ liệu, mỗi ô: qua `format_value`. Ô `None` bỏ qua (dòng 297–301).
  - **R7.** Chuỗi: nếu là URL `http(s)://...` thì thử `write_url`; nếu `write_url` trả lỗi khác 0 hoặc không phải URL thì ghi chuỗi thường, có định dạng ngắt dòng nếu có `\n` (dòng 302–310).
  - **R8.** `bool`: ghi bằng `write_boolean` với ô đánh dấu, văn bản đo độ rộng là `TRUE`/`FALSE` (dòng 311–313).
  - **R9.** `date` hoặc `time`: ghi bằng `write_datetime` với định dạng tương ứng; độ rộng đo theo `strftime` (dòng 314–321).
  - **R10.** Các kiểu còn lại (số): ghi bằng `write_number` (dòng 322–324).
  - **R11.** Độ rộng mỗi cột lấy giá trị lớn nhất (dòng 325).
  - **R12.** Đặt bộ lọc tự động trên toàn bảng (dòng 326).
  - **R13.** Cột có độ rộng lớn hơn 64 thì đặt bằng độ rộng đó, giới hạn 500 px (dòng 327–330).
- **Trường hợp biên:** bảng không có dòng dữ liệu thì `last_row = 0`, bộ lọc chỉ phủ dòng tiêu đề. `datetime` không được xử lý riêng ở R9 vì `isinstance(value, dt.date)` cũng đúng với `datetime`; định dạng chọn theo thứ tự `datetime`, `date`, `time` (dòng 277–285).

---

### #27 `QuestionColumn.value` — `columns.py:527-557` (CC 18)

- **Mục đích:** Trả giá trị câu trả lời của một câu hỏi cho một dòng, theo kiểu câu hỏi (variant).
- **Đầu vào:** `record`, `table`.
- **Đầu ra:** giá trị theo kiểu, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có câu trả lời: `None` (dòng 529–530).
  - **R2.** `multiple_choice`: danh sách chuỗi của các lựa chọn (dòng 532–533).
  - **R3.** `boolean`: `boolean_answer` (dòng 534–535).
  - **R4.** `file`: không có file thì `None`; có thì ghép URL gốc của sự kiện với `answer_file.url` (dòng 536–539).
  - **R5.** `date`/`datetime`: parse `answer` bằng `fromisoformat`. Lỗi `ValueError` thì trả `answer_string` hoặc `None` (dòng 540–544).
  - **R6.** `date`: trả phần ngày (dòng 545–546).
  - **R7.** `datetime` chưa có múi giờ: gắn múi giờ của sự kiện (dòng 547–549).
  - **R8.** `number`: parse `Decimal(answer)`. Lỗi `InvalidOperation` thì `None`. Chỉ trả khi là số hữu hạn (dòng 550–556).
  - **R9.** Các trường hợp còn lại, và kiểu `number` không hữu hạn: trả `answer_string` hoặc `None` (dòng 557).
- **Trường hợp biên:** `datetime` không đúng định dạng ISO trả chuỗi thay vì lỗi. `number` là `NaN` hoặc `Infinity` rơi xuống R9.

---

### #47 `ActionsColumn.render` — `columns.py:376-418` (CC 15)

- **Mục đích:** Dựng HTML cho cột thao tác: nút trực tiếp cho các thao tác có nhãn, và menu thả xuống cho các thao tác còn lại. Thao tác phá hủy đặt vào nhóm riêng dưới menu.
- **Đầu vào:** `record`, `table`.
- **Đầu ra:** HTML an toàn (`mark_safe`), hoặc chuỗi rỗng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có thao tác hoặc bản ghi không có `pk`: chuỗi rỗng (dòng 377–378).
  - **R2.** Lấy `request` từ ngữ cảnh bảng, và người dùng từ bảng hoặc request (dòng 380–381).
  - **R3.** Với mỗi thao tác hiển thị được với người dùng này: tạo URL.
  - **R4.** Thao tác `destructive`: đưa vào nhóm nguy hiểm, bỏ qua các bước sau (dòng 389–393).
  - **R5.** Thao tác `as_button` (mặc định đúng): thêm nút (dòng 394–395).
  - **R6.** Thao tác `in_menu` (mặc định đúng) và có nhãn hoặc tiêu đề: thêm mục menu (dòng 396–397).
  - **R7.** Có mục menu hoặc mục nguy hiểm: dựng menu thả xuống, có vạch ngăn nếu cả hai nhóm đều có (dòng 399–416).
  - **R8.** Kết quả là `<div class="action-column">` gồm nút và menu (dòng 417–418).
- **Trường hợp biên:** thao tác chỉ có nhóm nguy hiểm: không có vạch ngăn. Không có thao tác hiển thị được: chỉ còn `<div>` rỗng.

---

### #74 `XLSXSerializer.format_value` — `export.py:226-247` (CC 12)

- **Mục đích:** Chuyển một giá trị ô thành kiểu mà xlsxwriter ghi được.
- **Đầu ra:** `None`, `bool`, `int`, `float`, `Decimal`, `date`, `time`, hoặc `str`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Danh sách, tuple hoặc set: nối các phần tử bằng dấu phân cách (mặc định xuống dòng). Phần tử `bool` đổi thành "Yes"/"No" đã dịch. Phần tử `None` thành chuỗi rỗng. Phần tử khác được định dạng đệ quy (dòng 227–237).
  - **R2.** `datetime`: đổi sang múi giờ sự kiện (dòng 238–239).
  - **R3.** `date` trước năm 1900: trả chuỗi ISO, vì Excel hiển thị ngày đó thành `###` (dòng 240–242).
  - **R4.** `None` hoặc kiểu số, `bool`, `date`, `time`: trả nguyên giá trị (dòng 243–246).
  - **R5.** Các kiểu còn lại: `str(value)` (dòng 247).

---

### #135 `CSVSerializer.format_value` — `export.py:136-148` (CC 8)

- **Mục đích:** Chuyển một giá trị ô thành chuỗi cho file CSV.
- **Đầu ra:** `str`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `None` thành chuỗi rỗng (dòng 137–138).
  - **R2.** `bool` thành "Yes"/"No" đã dịch (dòng 139–140).
  - **R3.** Danh sách, tuple, set: nối các phần tử đã định dạng bằng dấu phân cách (dòng 141–143).
  - **R4.** `datetime`: đổi múi giờ sự kiện rồi ghi ISO (dòng 144–145).
  - **R5.** `date`, `time`: ghi ISO (dòng 146–147).
  - **R6.** Các kiểu còn lại: `str(value)` (dòng 148).
- **Khác với R1 của #74:** CSV không đổi `date` cũ, và `None` thành chuỗi rỗng ở mức đầu tiên.

---

### #152 `FunctionOrderMixin.__init__` — `columns.py:62-85` (CC 7)

- **Mục đích:** Chuẩn hóa tham số `order_by` của cột: tách các biểu thức tính toán thành tên trường phẳng để đưa cho lớp cha, và giữ ánh xạ tên trường → biểu thức.
- **Đầu vào:** `order_by`: `dict`, danh sách/tuple, một phần tử, hoặc `None`.
- **Tác dụng phụ:** đặt `self.order_function_lookup`; gọi `super().__init__`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `order_by` là `dict`: `order_function_lookup` là bản sao dict, và `order_by` thành danh sách các khóa (dòng 64–66).
  - **R2.** `order_by` truthy không phải dict: bọc thành tuple nếu cần (dòng 67–69).
  - **R3.** Với mỗi khóa: chuỗi thì giữ nguyên (dòng 72–74).
  - **R4.** Biểu thức: bỏ qua các lớp `Transform` bọc ngoài để lấy biểu thức nguồn đầu tiên, lấy tên trường của nó, lưu vào `order_function_lookup`, và thêm tên trường vào danh sách (dòng 76–82).
  - **R5.** Gọi `super().__init__` với danh sách đã chuẩn hóa (dòng 85).
  - **R6.** `order_by` falsy (`None`, rỗng): không có ánh xạ, chỉ gọi lớp cha (dòng 67 không chạy).
- **Trường hợp biên:** biểu thức bọc nhiều lớp `Transform` chỉ được lấy đến biểu thức gốc.

---

### #153 `TemplateColumn.render` — `columns.py:174-216` (CC 7)

- **Mục đích:** Render ô bằng template, đưa thêm ngữ cảnh của bảng và bản ghi, luôn tự động escape.
- **Đầu vào:** `record`, `table`, `value`, `bound_column`, `kwargs["bound_row"]`.
- **Đầu ra:** chuỗi HTML, hoặc `self.placeholder` khi kết quả rỗng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy ngữ cảnh từ `table.context`; gán `table`; chuyển sang `Context` nếu cần (dòng 179–182).
  - **R2.** Với mỗi khóa trong `template_context`: nếu là hàm thì gọi với `(record, table)`, nếu không thì dùng giá trị (dòng 183–187).
  - **R3.** Gán bản ghi vào tên đối tượng ngữ cảnh (dòng 188).
  - **R4.** Thêm các biến `default`, `column`, `record`, `value`, `row_counter` và `extra_context` (dòng 190–197).
  - **R5.** Trong khi render, bật tự động escape và khôi phục sau đó (dòng 199–201, 212–213).
  - **R6.** Có `template_code`: render chuỗi đó. Không có: dùng template đã cache theo `template_name` (dòng 203–211).
  - **R7.** Kết quả rỗng (sau khi bỏ khoảng trắng): trả `placeholder` (dòng 214–215).

---

### #154 `ActionsColumn._render_button` — `columns.py:330-354` (CC 7)

- **Mục đích:** Dựng HTML một nút hoặc liên kết thao tác.
- **Đầu vào:** `action` (dict), `record`, `url`, `label`.
- **Đầu ra:** chuỗi HTML.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có nhãn: lớp CSS `btn btn-sm btn-{color}`. Không có nhãn: lớp `table-action` (dòng 332–335).
  - **R2.** Có tiêu đề và có nhãn: thuộc tính `title`. Không nhãn: `aria-label`, tooltip (dòng 336–346).
  - **R3.** Có biểu tượng: thêm biểu tượng. Có nhãn: thêm nhãn đã escape (dòng 347–349).
  - **R4.** `url is None`: dựng `<button>`. Ngược lại: dựng `<a href>` với URL đã escape (dòng 352–354).
- **Trường hợp biên:** không có nhãn và không có tiêu đề: không có thuộc tính tiêu đề. Chuỗi trong `css_class` và `url` đều escape.

---

### #207 `filters_to_querydict` — `export.py:366-373` (CC 5)

- **Mục đích:** Chuyển dict bộ lọc thành `QueryDict` có thể chỉnh sửa.
- **Đầu vào:** `filters`: dict hoặc `None`.
- **Đầu ra:** `QueryDict` không bất biến.
- **Quy tắc nghiệp vụ:**
  - **R1.** `filters` là `None` thì coi như dict rỗng (dòng 368).
  - **R2.** Giá trị là list hoặc tuple: `setlist` với các phần tử đổi thành chuỗi (dòng 369–370).
  - **R3.** Giá trị khác: gán một chuỗi (dòng 371–372).

---

### #332 `ColourColumn.value` — `columns.py:145-148` (CC 2)

- **Mục đích:** Lấy giá trị hiển thị của cột màu.
- **Quy tắc nghiệp vụ:**
  - **R1.** Giá trị có thuộc tính `color`: trả `str(value)` (dòng 146–147).
  - **R2.** Các trường hợp còn lại: trả nguyên giá trị (dòng 148).

---

### #333 `QuestionColumn.apply_custom_ordering` — `columns.py:497-507` (CC 2)

- **Mục đích:** Sắp xếp các dòng theo câu trả lời của một câu hỏi bằng annotation con.
- **Đầu vào:** `queryset`, `is_descending`.
- **Đầu ra:** `(queryset, [khóa_sắp_xếp])`.
- **Tác dụng phụ:** thêm annotation vào queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tên trường khóa ngoại lấy từ `answer_field` của `target` câu hỏi, thêm `_id` (dòng 499).
  - **R2.** Truy vấn con lấy `answer` của câu trả lời cho câu hỏi này, khớp với `pk` của dòng (dòng 500–502).
  - **R3.** Annotation có tên `_question_{id}_answer` (dòng 504–505).
  - **R4.** Khóa sắp xếp là tên annotation, có dấu `-` nếu giảm dần (dòng 506–507).

---

### #334 `TableSerializer.__init__` — `export.py:47-49` (CC 2)

- **Mục đích:** Lưu sự kiện và hợp nhất tùy chọn xuất với tùy chọn mặc định.
- **Đầu vào:** `event`, `options=None`.
- **Tác dụng phụ:** đặt `self.event`, `self.options`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `options` = mặc định của sự kiện, ghi đè bằng `options` truyền vào (dòng 48–49). Khóa trùng: giá trị truyền vào thắng.

---

### #335 `render_export` — `export.py:414-421` (CC 2)

- **Mục đích:** Điểm vào để xuất một bảng theo cấu hình đã lưu.
- **Đầu vào:** `event`, `user`, `config` (dict), `file`.
- **Ngoại lệ:** `ExportError("unknown format")` khi không tìm được serializer (dòng 416–417).
- **Tác dụng phụ:** ghi vào `file`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tìm lớp serializer theo `config["serializer"]`. Không có thì ném `ExportError` (dòng 415–417).
  - **R2.** Tạo serializer với `serializer_options` từ cấu hình (dòng 418).
  - **R3.** Trong múi giờ của sự kiện: dựng bảng xuất theo `event`, `user`, `config`, rồi gọi `serializer.export` (dòng 419–421).

## Đợt 5 — bộ lọc bảng và bảng ban tổ chức (18 unit trong mẫu 400)

Nguồn mã: `src/pretalx/common/tables/filters.py`, `src/pretalx/orga/tables/submission.py`, `cfp.py`, `speaker.py` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #6 `ReviewTable.__init__` — `orga/tables/submission.py:606-709` (CC 27)

- **Mục đích:** Khởi tạo bảng review: xác định quyền người xem (xem tất cả review, là reviewer, xem diễn giả, chấp nhận bài), thêm cột điểm độc lập và cột thao tác, rồi ẩn các cột người xem không được xem.
- **Đầu vào:** `can_see_all_reviews`, `is_reviewer`, `can_view_speakers`, `can_accept_submissions`, `independent_categories`, `aggregate_method`, `request_user` (đều mặc định `None` để tự tính); `**kwargs` có `event`, `user`.
- **Tác dụng phụ:** đặt các thuộc tính quyền; thêm cột vào `extra_columns`; sửa `self.exclude`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `request_user` là `request_user` truyền vào, hoặc `user` (dòng 620).
  - **R2.** `has_user` = có sự kiện, có người dùng và người dùng có `pk` (dòng 621).
  - **R3.** `aggregate_method` mặc định lấy từ cấu hình review của sự kiện, hoặc `"mean"` nếu không có sự kiện (dòng 622–625).
  - **R4.** `can_see_all_reviews` mặc định tính bởi `get_can_see_all_reviews` (dòng 626–627).
  - **R5.** `is_reviewer` mặc định đúng khi người dùng có quyền `create_review`, hoặc đã có review trong sự kiện (dòng 628–632).
  - **R6.** `can_view_speakers` mặc định đúng khi có quyền `reviewer_list_speakerprofile` (dòng 633–636).
  - **R7.** `can_accept_submissions` mặc định đúng khi có quyền `accept_or_reject_submission` và sự kiện có bài ở trạng thái `SUBMITTED` (dòng 637–642).
  - **R8.** `independent_categories` mặc định là các hạng mục điểm độc lập đang bật của sự kiện, hoặc rỗng (dòng 643–648).
  - **R9.** Với mỗi hạng mục độc lập, thêm cột `independent_score_<pk>` (dòng 656–668).
  - **R10.** Nếu có thể chấp nhận bài, thêm cột `actions`: xuất khẩu bị loại, không sắp xếp (dòng 670–685).
  - **R11.** Gọi `super().__init__` với các cột thêm (dòng 687–688).
  - **R12.** Nếu xem được tất cả review: ẩn điểm trung bình hoặc trung vị tùy `aggregate_method`. Không xem được: ẩn cả hai (dòng 690–696).
  - **R13.** Không phải reviewer: ẩn `user_score` (dòng 698–699).
  - **R14.** Không xem được diễn giả: ẩn `speakers` (dòng 701–702).
  - **R15.** Ẩn `tags` trừ khi đã bị ẩn sẵn, đang xuất, hoặc bộ lọc đã chọn `tags` (dòng 704–709).
- **Trường hợp biên:** không có người dùng hoặc sự kiện thì mọi quyền là sai, không tính truy vấn.

---

### #36 `ReviewTable._load_all_scores` — `orga/tables/submission.py:770-817` (CC 17)

- **Mục đích:** Nạp điểm độc lập của các bài trong bảng vào `_scores_cache` theo một lần truy vấn.
- **Tác dụng phụ:** đặt `_scores_cache`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy `pk` các bài trong dòng hiện tại. Nếu thuộc tính lỗi thì dùng dữ liệu thô (dòng 771–777).
  - **R2.** Không có bài: cache rỗng, thoát (dòng 779–781).
  - **R3.** Lấy các review của các bài, nạp kèm điểm (dòng 783–786).
  - **R4.** Người xem thấy tất cả review: gom điểm theo bài và hạng mục độc lập. Tính trung vị nếu `aggregate_method == "median"`, không thì trung bình (`fmean`). Làm tròn một chữ số thập phân (dòng 791–809).
  - **R5.** Người xem chỉ thấy review của chính mình: lưu điểm của review đó theo bài (dòng 810–816).
- **Trường hợp biên:** không có bài thì không truy vấn review.

---

### #155 `ChoiceFilter._grouped_choices` — `common/tables/filters.py:311-321` (CC 7)

- **Mục đích:** Gom các lựa chọn liên tiếp có cùng nhóm thành một mục nhóm trong danh sách chọn.
- **Đầu ra:** danh sách, mỗi phần tử là `(nhóm, [(giá_trị, nhãn), ...])` hoặc `(giá_trị, nhãn)` khi không có nhóm.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nhóm của mỗi lựa chọn là `str(choice.group)` hoặc chuỗi rỗng (dòng 314).
  - **R2.** Có nhóm và phần tử cuối cùng có cùng nhóm: thêm vào nhóm đó (dòng 315–316).
  - **R3.** Có nhóm nhưng khác nhóm trước đó hoặc là phần tử đầu: tạo nhóm mới (dòng 317–318).
  - **R4.** Không có nhóm: thêm lựa chọn đứng riêng (dòng 319–320).
- **Trường hợp biên:** hai nhóm cùng tên nhưng không liền nhau sẽ tạo hai mục riêng.

---

### #156 `TableFilterSet.values` — `common/tables/filters.py:507-522` (CC 7)

- **Mục đích:** Phân tích tham số từ request thành giá trị cho từng bộ lọc.
- **Đầu ra:** dict `{tên_bộ_lọc: giá_trị}`.
- **Tác dụng phụ:** đặt `table_filter.value`; có thể áp giá trị mặc định.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nếu bật `apply_initials` và không có tham số nào: áp giá trị khởi tạo (dòng 508–509).
  - **R2.** Với mỗi bộ lọc: nếu có tham số của bộ lọc trong dữ liệu và bộ lọc không khả dụng thì thay dữ liệu bằng `QueryDict` rỗng (dòng 516–520). Lý do: không đánh giá lựa chọn một cách lười khi không cần.
  - **R3.** Phân tích dữ liệu bằng `parse` rồi gán vào `value` và kết quả (dòng 521).

---

### #246 `SubmissionValuesMixin.get_filter_options` — `orga/tables/submission.py:178-183` (CC 4)

- **Mục đích:** Bổ sung tùy chọn bộ lọc theo vai trò người dùng.
- **Đầu ra:** dict tùy chọn.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy tùy chọn từ lớp cha (dòng 179).
  - **R2.** Thêm `can_view_speakers` (dòng 180).
  - **R3.** Người dùng đã có `pk` và chỉ là reviewer của sự kiện: thêm `limit_tracks` là các track người đó được review (dòng 181–182).

---

### #247 `ReviewTable.get_can_see_all_reviews` — `orga/tables/submission.py:712-715` (CC 4)

- **Mục đích:** Cho biết người dùng có quyền xem mọi review của sự kiện hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Thiếu sự kiện, thiếu người dùng, hoặc người dùng không có `pk`: `False` (dòng 713–714).
  - **R2.** Còn lại: có quyền `list_all_review` trên sự kiện (dòng 715).

---

### #286 `SubmissionValuesMixin._anonymisable` — `orga/tables/submission.py:131-134` (CC 3)

- **Mục đích:** Trả giá trị thuộc tính, nhưng ẩn danh nếu người xem không được xem diễn giả và bài đã ẩn danh.
- **Đầu vào:** `record`, `attribute`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Người xem không được xem diễn giả và bài đã ẩn danh: trả `record.get_anonymised(attribute)` (dòng 132–133).
  - **R2.** Các trường hợp còn lại: trả `getattr(record, attribute)` (dòng 134).

---

### #336 `TableFilter.field` (property) — `common/tables/filters.py:125-126` (CC 2)

- **Mục đích:** Tên trường thực tế của bộ lọc trong queryset.
- **Đầu ra:** `self._field` nếu có, không thì `self.name`.

---

### #337 `TableFilter.template_name` (property) — `common/tables/filters.py:133-135` (CC 2)

- **Mục đích:** Chọn template hiển thị bộ lọc.
- **Quy tắc nghiệp vụ:**
  - **R1.** Điều khiển là `RANGE`: dùng `controls/range.html`. Các điều khiển khác: dùng `controls/widget.html` (dòng 134–135).

---

### #338 `BooleanFilter.get_pills` — `common/tables/filters.py:403-404` (CC 2)

- **Mục đích:** Hiển thị nhãn viên bộ lọc đúng/sai.
- **Quy tắc nghiệp vụ:**
  - **R1.** Giá trị truthy chuyển thành chuỗi `"true"`, falsy thành `"false"`, rồi gọi lớp cha (dòng 404).

---

### #339 `TableFilterSet.filtered_count` (cached_property) — `common/tables/filters.py:602-605` (CC 2)

- **Mục đích:** Số dòng sau khi lọc.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chưa có queryset đã lọc: `0` (dòng 603–604).
  - **R2.** Còn lại: `count()` của queryset đã lọc (dòng 605).

---

### #361 `SubmitterAccessCodeTable.render_maximum_uses` — `orga/tables/cfp.py:77-78` (CC 2)

- **Mục đích:** Hiển thị số lần dùng tối đa của mã truy cập.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `maximum_uses` truthy: hiển thị số đó. Không có hoặc bằng 0: hiển thị `∞` (dòng 78).
- **Trường hợp biên:** `maximum_uses = 0` hiển thị `∞`, không phải `0`.

---

### #362 `SubmitterAccessCodeTable.value_submission_types` — `orga/tables/cfp.py:83-86` (CC 2)

- **Mục đích:** Giá trị dùng để xuất và sắp xếp cột loại bài áp dụng cho mã.
- **Đầu ra:** danh sách tên các loại bài của mã.

---

### #363 `TrackTable.__init__` — `orga/tables/cfp.py:181-185` (CC 2)

- **Mục đích:** Ẩn cột đăng ký khán giả khi tính năng `attendee_signup` của sự kiện đang tắt.
- **Tác dụng phụ:** thêm `attendee_signup_required` vào `self.exclude`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi khởi tạo lớp cha, rồi chuyển `exclude` thành danh sách có thể sửa (dòng 182–183).
  - **R2.** Tính năng `attendee_signup` tắt: thêm cột vào danh sách ẩn (dòng 184–185).

---

### #364 `SpeakerInformationTable.__init__` — `orga/tables/speaker.py:63-67` (CC 2)

- **Mục đích:** Ẩn cột `limit_tracks` khi sự kiện không có track đang hoạt động.
- **Tác dụng phụ:** thêm `limit_tracks` vào `self.exclude`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi khởi tạo lớp cha, chuyển `exclude` thành danh sách có thể sửa (dòng 64–65).
  - **R2.** Sự kiện không có track đang hoạt động: thêm `limit_tracks` vào danh sách ẩn (dòng 66–67).

---

### #365 `SpeakerTable.value_has_arrived` — `orga/tables/speaker.py:285-288` (CC 2)

- **Mục đích:** Giá trị "đã đến" của diễn giả, dùng để xuất và sắp xếp.
- **Đầu ra:** `None` hoặc `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Diễn giả không có bài được chấp nhận (`accepted_submission_count` falsy): `None` (dòng 286–287).
  - **R2.** Còn lại: giá trị `has_arrived` (dòng 288).
- **Trường hợp biên:** diễn giả không có bài được chấp nhận luôn có giá trị `None`, không phải `False`.

---

### #366 `SpeakerTable.render_speaker_type` — `orga/tables/speaker.py:318-321` (CC 2)

- **Mục đích:** Hiển thị loại diễn giả: do ban tổ chức quản lý hay tự quản lý.
- **Đầu ra:** chuỗi đã dịch.
- **Quy tắc nghiệp vụ:**
  - **R1.** Hồ sơ được quản lý (`is_managed`): "Managed" (dòng 319–320).
  - **R2.** Còn lại: "Self-managed" (dòng 321).

---

### #367 `ReviewTable._raw_score` — `orga/tables/submission.py:506-507` (CC 2)

- **Mục đích:** Chuyển điểm thô thành `Decimal` với một chữ số thập phân.
- **Đầu vào:** `value`.
- **Đầu ra:** `None` hoặc `Decimal`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `value is None`: `None` (dòng 507).
  - **R2.** Còn lại: `Decimal` được định dạng với một chữ số thập phân (dòng 507).
- **Trường hợp biên:** giá trị `0` không bị coi là thiếu, vì chỉ kiểm tra `is None`.

## Đợt 6 — `orga/views/cfp.py` và `review.py` (20 unit trong mẫu 400)

Nguồn mã: `src/pretalx/orga/views/cfp.py` và `review.py` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #42 `CfPEditorMixin._build_field_data` — `cfp.py:975-1026` (CC 16)

- **Mục đích:** Dựng dữ liệu hiển thị cho một trường trong trình chỉnh sửa CfP của ban tổ chức: nhãn, help text, bắt buộc, độ dài, và trường form đã gắn nhãn tùy chỉnh.
- **Đầu vào:** `key`, `fields_config` (danh sách cấu hình trường của bước), `step`, `form`, `auto_required` (tập khóa bắt buộc tự động).
- **Đầu ra:** dict, hoặc `None` khi trường không được hỏi và không bị ẩn tự động.
- **Tác dụng phụ:** đổi `label` và `help_text` của trường form nếu có nội dung tùy chỉnh đa ngôn ngữ.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy lý do ẩn tự động và cờ bắt buộc tự động (dòng 976–977).
  - **R2.** Lấy cấu hình trường từ `cfp.fields`, mặc định từ `default_fields()` (dòng 979–981). Mặc định visibility là `do_not_ask`.
  - **R3.** Trường bắt buộc tự động: visibility thành `required` (dòng 983–984).
  - **R4.** `do_not_ask` và không có lý do ẩn: trả `None`, trường không hiển thị (dòng 985–986).
  - **R5.** Nhãn và help text tùy chỉnh lấy từ `fields_config`. Nếu là dict thì bọc thành `LazyI18nString` (dòng 988–995).
  - **R6.** Nhãn: dùng nhãn tùy chỉnh nếu có nội dung đa ngôn ngữ, không thì `get_field_label` (dòng 997–1001).
  - **R7.** Nếu form có trường này: gán nhãn và help text tùy chỉnh (đã render bằng `rich_text`) vào trường form (dòng 1003–1009).
  - **R8.** `required`: `None` khi `do_not_ask`, ngược lại `visibility == "required"` (dòng 1015–1017).
  - **R9.** Trả dict gồm `min_length`, `max_length`, `max`, `is_question=False`, `default_value`, `auto_hidden_reason`, `is_auto_required` (dòng 1011–1025).
- **Trường hợp biên:** `do_not_ask` nhưng có lý do ẩn tự động: vẫn trả dict, `required=None`. Trường không có trong form: `form_field=None`.

---

### #55 `ReviewDashboard.post` — `review.py:143-212` (CC 14)

- **Mục đích:** Chấp nhận hoặc từ chối hàng loạt bài đang chờ được chọn trên bảng review.
- **Đầu vào:** `request.POST` có các khóa `s-<mã bài>` với giá trị `accept` hoặc `reject`.
- **Đầu ra:** `super().get(...)` (render lại trang), sau khi đặt thông báo.
- **Tác dụng phụ:** đổi trạng thái bài (hoặc đặt trạng thái chờ); gửi thông báo.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bỏ qua khóa không bắt đầu bằng `s-` hoặc giá trị không phải `accept`/`reject` (dòng 151–153).
  - **R2.** Tìm bài có trạng thái `SUBMITTED` và mã đó. Không tìm thấy hoặc mã sai kiểu: đếm lỗi (dòng 155–164).
  - **R3.** Không có quyền `accept_or_reject_submission` trên bài: đếm lỗi (dòng 165–169).
  - **R4.** Đang ở chế độ chờ (`pending`): đặt trạng thái chờ. Không ở chế độ chờ: đổi trạng thái ngay với `orga=True`, và ghi nhận diễn giả chưa có tài khoản để báo sau (dòng 170–178).
  - **R5.** Tăng bộ đếm theo giá trị (dòng 179).
  - **R6.** Có diễn giả chưa có tài khoản: cảnh báo kèm danh sách tên (dòng 180–193).
  - **R7.** Có ít nhất một bài được chấp nhận hoặc từ chối: thông báo thành công, kèm số lỗi nếu có (dòng 194–204).
  - **R8.** Không có bài nào được đổi: thông báo lỗi với số bài không đổi được (dòng 205–211).
- **Trường hợp biên:** số lỗi chỉ được ghi thêm khi có ít nhất một bài đổi thành công.

---

### #64 `QuestionView.form_valid` — `cfp.py:415-462` (CC 13)

- **Mục đích:** Lưu câu hỏi tùy chỉnh (tạo mới hoặc sửa), kèm các lựa chọn khi biến thể là chọn từ danh sách, và ghi nhật ký.
- **Đầu ra:** kết quả của `super().form_valid`, hoặc `form_invalid`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gán sự kiện cho câu hỏi. Ghi lại có phải tạo mới không (dòng 416–417).
  - **R2.** Biến thể `choices` hoặc `multiple_choice`: lấy các dòng lựa chọn đã thay đổi và chưa bị đánh dấu xóa (dòng 419–425).
  - **R3.** Vừa có file lựa chọn vừa có dòng lựa chọn thay đổi: báo lỗi và trả `form_invalid` (dòng 426–433).
  - **R4.** Không có file lựa chọn: formset phải hợp lệ, nếu không thì `form_invalid`. Đặt `save_options=True` (dòng 434–437).
  - **R5.** Sửa câu hỏi: lấy trạng thái cũ (dòng 440–444).
  - **R6.** Lưu bằng lớp cha, không ghi nhật ký tự động (`skip_logging=True`) (dòng 446).
  - **R7.** Nếu `save_options`: lưu formset lựa chọn gắn với câu hỏi (dòng 448–449).
  - **R8.** Tạo mới: ghi nhật ký `.create`. Sửa: ghi nhật ký `.update` với dữ liệu cũ và mới (dòng 451–460).
- **Trường hợp biên:** biến thể không phải chọn từ danh sách không chạy R2–R4, `save_options` vẫn là `False`.

---

### #98 `QuestionView.base_search_url` — `cfp.py:362-381` (CC 11)

- **Mục đích:** Dựng URL tìm kiếm có sẵn bộ lọc câu hỏi, để chuyển tới danh sách bài hoặc diễn giả đã trả lời câu hỏi đó.
- **Đầu ra:** chuỗi URL, hoặc `None` nếu không có đối tượng hoặc câu hỏi thuộc đối tượng `reviewer`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có đối tượng hoặc `target == "reviewer"`: `None` (dòng 363–364).
  - **R2.** Đọc tham số `role`, `track`, `submission_type` từ GET (dòng 365–367).
  - **R3.** Đối tượng là bài (`submission`): bắt đầu từ URL bài của ban tổ chức (dòng 368–369).
  - **R4.** Vai trò `accepted` thêm bộ lọc trạng thái `accepted` và `confirmed`. Vai trò `confirmed` thêm `confirmed` (dòng 370–374).
  - **R5.** Có `track` hoặc `submission_type`: thêm bộ lọc tương ứng (dòng 375–378).
  - **R6.** Đối tượng là diễn giả (không phải bài): URL bắt đầu từ danh sách diễn giả, không có bộ lọc vai trò, track, loại bài (dòng 379–380).
  - **R7.** Kết quả luôn kết thúc bằng `question_<id>=` (dòng 381).
- **Trường hợp biên:** vai trò khác `accepted` và `confirmed` không đổi URL.

---

### #99 `BulkTagging.post` — `review.py:409-450` (CC 11)

- **Mục đích:** Thêm hoặc bỏ một nhóm thẻ cho các bài được chọn cùng lúc.
- **Đầu ra:** `redirect` tới `next_url`, hoặc `super().get(...)`.
- **Tác dụng phụ:** thêm hoặc xóa thẻ của các bài; gửi thông báo.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form thẻ không hợp lệ: báo lỗi và render lại (dòng 410–412).
  - **R2.** Lấy thẻ và hành động (`add` hoặc khác) từ form (dòng 414–415).
  - **R3.** Lấy mã bài từ các khóa `s-` có giá trị `on` (dòng 416–420).
  - **R4.** Không chọn bài nào: cảnh báo "No proposals were selected." và render lại (dòng 422–424).
  - **R5.** Với mỗi bài trong `self.submissions`: `add` thì thêm thẻ, khác thì xóa thẻ. Đếm số bài (dòng 426–433).
  - **R6.** Có bài được xử lý: thông báo thành công, theo hành động (dòng 435–444).
  - **R7.** Có `next_url` trong request: chuyển tới đó. Không có: render lại (dòng 446–450).
- **Trường hợp biên:** không chọn bài nào thì không thay đổi thẻ.

---

### #143 `CfPEditorMixin._get_ordered_field_keys` — `cfp.py:961-973` (CC 8)

- **Mục đích:** Xác định thứ tự các khóa trường trong một bước CfP: theo cấu hình đã lưu, các trường còn lại nối sau, và các trường bắt buộc luôn đứng đầu.
- **Đầu vào:** `fields_config`, `step_fields` (tập khóa có trong bước), `always_required`.
- **Đầu ra:** danh sách khóa.
- **Quy tắc nghiệp vụ:**
  - **R1.** `always_required` mặc định là tập rỗng (dòng 962).
  - **R2.** Có cấu hình: lấy khóa theo thứ tự cấu hình, bỏ mục không có khóa (dòng 963–964).
  - **R3.** Với mỗi khóa trong `step_fields` không có trong cấu hình: nếu thuộc `always_required` thì chèn lên đầu, không thì nối cuối (dòng 965–970).
  - **R4.** Không có cấu hình: thứ tự là thứ tự của `step_fields` (dòng 971–972).
- **Trường hợp biên:** khóa bắt buộc đã có trong cấu hình giữ vị trí cấu hình, không bị chèn lại.

---

### #169 `QuestionView.get_context_data` — `cfp.py:383-413` (CC 7)

- **Mục đích:** Dựng ngữ cảnh trang câu hỏi: danh sách theo nhóm đối tượng, hoặc chi tiết kèm tóm tắt câu trả lời.
- **Đầu ra:** dict ngữ cảnh.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `form` trong kết quả: thêm `formset` (dòng 386–387).
  - **R2.** Hành động `list`: thêm tab nhóm đối tượng, bảng, và `create_url` nếu có quyền tạo (dòng 389–395).
  - **R3.** Không có đối tượng: trả ngữ cảnh hiện tại (dòng 397–398).
  - **R4.** Có đối tượng: thêm tóm tắt câu trả lời theo phạm vi bài và diễn giả, và JSON của câu trả lời nhóm (dòng 400–408).
  - **R5.** Hành động `detail`: thêm `base_search_url`, `filterset`, `filter_table_name` (dòng 409–412).

---

### #171 `BulkReview.post` — `review.py:342-375` (CC 7)

- **Mục đích:** Lưu điểm review của một bài từ bảng review hàng loạt, với phản hồi cho cả yêu cầu thường lẫn HTMX.
- **Đầu ra:** `redirect` (yêu cầu thường), `HttpResponse 404` (HTMX không tìm thấy bài), hoặc `render` một dòng bảng.
- **Tác dụng phụ:** lưu điểm review của người dùng với bài.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không tìm thấy bài theo `_submission`: HTMX thì 404, không thì báo lỗi và chuyển về trang hiện tại (dòng 345–349).
  - **R2.** Lấy review hiện có của người dùng với bài, nạp kèm điểm (dòng 351–355). Không có thì tạo mới khi lưu.
  - **R3.** Dựng form với dữ liệu POST (dòng 356).
  - **R4.** Form hợp lệ: lưu nếu có thay đổi (dòng 358–360). Yêu cầu thường: thông báo và chuyển về trang hiện tại. HTMX: dòng có trạng thái `saved` (dòng 361–364).
  - **R5.** Form không hợp lệ: yêu cầu thường thì báo lỗi và chuyển về, HTMX thì dòng có trạng thái `error` (dòng 365–369).
  - **R6.** Trả dòng đã render (dòng 371–374).

---

### #214 `QuestionView.order_handler` — `cfp.py:261-277` (CC 5)

- **Mục đích:** Lưu thứ tự kéo-thả của câu hỏi trong một nhóm đối tượng.
- **Đầu ra:** `self.list(...)`, hoặc `HttpResponseBadRequest`, hoặc `permission_denied()`, hoặc ném `Http404`.
- **Ngoại lệ:** `Http404` khi nhóm đối tượng không hợp lệ (dòng 265–266).
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có quyền cập nhật: từ chối (dòng 262–263).
  - **R2.** Nhóm đối tượng (`target` trong GET) không nằm trong danh sách cho phép: 404 (dòng 264–266).
  - **R3.** Có tham số `order` trong POST: phân tích thứ tự kéo-thả. Không phân tích được: 400 "Invalid order parameter" (dòng 267–270).
  - **R4.** Sắp lại câu hỏi theo thứ tự đó trong nhóm đối tượng (dòng 271–276).
  - **R5.** Trả danh sách (dòng 277).

---

### #215 `ReviewSubmission.form_valid` — `review.py:679-691` (CC 5)

- **Mục đích:** Lưu review của một bài, kèm câu hỏi review và thẻ nếu có.
- **Đầu ra:** kết quả của `super().form_valid`, hoặc `form_invalid`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form câu hỏi không hợp lệ: báo lỗi và trả `form_invalid` (dòng 680–682).
  - **R2.** Form thẻ có mặt nhưng không hợp lệ: báo lỗi và trả `form_invalid` (dòng 683–685).
  - **R3.** Lưu review qua lớp cha (dòng 686).
  - **R4.** Gắn review vào form câu hỏi rồi lưu (dòng 687–688).
  - **R5.** Có form thẻ thì lưu (dòng 689–690).

---

### #216 `ReviewSubmission.post` — `review.py:693-706` (CC 5)

- **Mục đích:** Xử lý hai nút phụ của trang review: "bỏ qua" (abstain) và "làm sau" (skip for now). Các trường hợp khác đi tới lưu thông thường.
- **Đầu ra:** `redirect` tới trang tiếp theo, hoặc kết quả `super().post`.
- **Tác dụng phụ:** `abstain` tạo review rỗng (nếu chưa có); `skip_for_now` ghi bài vào danh sách bỏ qua trong session.
- **Quy tắc nghiệp vụ:**
  - **R1.** `review_submit == "abstain"`: tạo review rỗng với người dùng và bài nếu chưa có, rồi chuyển tới trang tiếp theo (dòng 694–699).
  - **R2.** `review_submit == "skip_for_now"`: thêm `pk` bài vào danh sách session `<slug>_ignored_reviews`, rồi chuyển tới trang tiếp theo (dòng 700–705).
  - **R3.** Các trường hợp còn lại, kể cả mặc định `save`: gọi `super().post` (dòng 706).
- **Trường hợp biên:** `review_submit` vắng mặt được coi là `save`.

---

### #248 `get_field_label` — `cfp.py:839-847` (CC 4)

- **Mục đích:** Lấy nhãn hiển thị cho một khóa trường CfP.
- **Đầu vào:** `field_key`, `model`.
- **Đầu ra:** chuỗi nhãn.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nhãn được cấu hình trong `cfp_field_labels()`: dùng nhãn đó (dòng 840–841).
  - **R2.** Khóa là trường của `model`: dùng `verbose_name` (dòng 842–847).
  - **R3.** Không phải trường của model: đổi `_` thành khoảng trắng và viết hoa chữ đầu mỗi từ (dòng 844–845).

---

### #289 `QuestionView.get_generic_title` — `cfp.py:279-287` (CC 3)

- **Mục đích:** Tiêu đề trang câu hỏi.
- **Đầu vào:** `instance=None`.
- **Đầu ra:** chuỗi đã dịch.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `instance`: "Custom field" kèm câu hỏi trong dấu ngoặc (dòng 280–284).
  - **R2.** Hành động `create`: "New custom field" (dòng 285–286).
  - **R3.** Còn lại: "Custom fields" (dòng 287).

---

### #292 `ReviewSubmission.qform` (cached_property) — `review.py:622-631` (CC 3)

- **Mục đích:** Form câu hỏi dành cho reviewer trên trang review.
- **Đầu ra:** `QuestionsForm`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `target="reviewer"`, gắn sự kiện, người dùng, review hiện tại, và chế độ chỉ đọc (dòng 623–630).
  - **R2.** Dữ liệu và file chỉ được gắn khi yêu cầu là POST (dòng 626–627).

---

### #293 `ReviewAssignment.form_type` (cached_property) — `review.py:823-827` (CC 3)

- **Mục đích:** Loại form phân công review theo hướng: theo reviewer hay theo bài.
- **Đầu ra:** `"reviewer"` hoặc `"submission"`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có tham số `direction`, hoặc giá trị không thuộc hai giá trị cho phép: `"reviewer"` (dòng 825–826).
  - **R2.** Còn lại: trả đúng giá trị `direction` (dòng 827).

---

### #369 `CfPTextDetail.form_valid` — `cfp.py:158-179` (CC 2)

- **Mục đích:** Lưu cài đặt văn bản CfP và các cài đặt sự kiện đi kèm, có ghi nhật ký cả hai.
- **Đầu ra:** kết quả của `super().form_valid`, hoặc `form_invalid`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form phụ không hợp lệ: báo lỗi và trả `form_invalid`. Nhánh này không thể xảy ra qua POST vì form chỉ có trường boolean tùy chọn (dòng 159–161, đánh dấu `pragma: no cover`).
  - **R2.** Báo lưu thành công (dòng 162).
  - **R3.** Ghi nhật ký thay đổi của CfP (`pretalx.cfp.update`) và của sự kiện (`pretalx.event.update`) cho cả hai form (dòng 163–176).
  - **R4.** Trong vùng ghi nhật ký: lưu form chính rồi lưu form phụ (dòng 177–178).

---

### #370 `QuestionView.target_tables` (cached_property) — `cfp.py:250-251` (CC 2)

- **Mục đích:** Dựng bảng câu hỏi cho từng nhóm đối tượng được phép.
- **Đầu ra:** dict `{slug: bảng}`.

---

### #371 `AccessCodeView.get_context_data` — `cfp.py:766-774` (CC 2)

- **Mục đích:** Thêm danh sách bài dùng mã truy cập vào trang chi tiết và trang cập nhật.
- **Đầu ra:** dict ngữ cảnh.
- **Quy tắc nghiệp vụ:**
  - **R1.** Hành động `detail` hoặc `update`: thêm `submissions`, loại bài nháp, sắp xếp diễn giả (dòng 768–773).
  - **R2.** Các hành động khác: không thêm (dòng 774).

---

### #376 `ReviewDashboard.can_accept_submissions` (cached_property) — `review.py:102-107` (CC 2)

- **Mục đích:** Cho biết người dùng có thể chấp nhận hoặc từ chối bài trên bảng review hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Sự kiện có ít nhất một bài `SUBMITTED` (dòng 103–104).
  - **R2.** Người dùng có quyền `accept_or_reject_submission` trên sự kiện (dòng 105–106).
  - **R3.** Kết quả là `R1 and R2`.

---

### #377 `BulkReview._build_row` — `review.py:300-308` (CC 2)

- **Mục đích:** Dựng dữ liệu một dòng của bảng review hàng loạt.
- **Đầu vào:** `submission`, `form`, `state="initial"`.
- **Đầu ra:** dict gồm `submission`, `form`, `score_fields`, `state`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `score_fields` là danh sách trường điểm của form, theo từng hạng mục của `self.categories` (dòng 304–306).
  - **R2.** `state` mặc định `"initial"` (dòng 307).

## Đợt 7 — `orga/views/` (submission, schedule, speaker, exports) (18 unit trong mẫu 400)

Nguồn mã: `src/pretalx/orga/views/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #8 `SubmissionContent.form_valid` — `submission.py:675-746` (CC 26)

- **Mục đích:** Lưu bài nộp từ phía ban tổ chức: tạo mới (kèm diễn giả và tags) hoặc cập nhật (kèm câu trả lời, tài nguyên và lịch), rồi ghi nhật ký thay đổi.
- **Đầu vào:** `form` (form bài đã hợp lệ về cấu trúc).
- **Đầu ra:** `redirect` tới trang thành công, hoặc kết quả `super().form_valid`, hoặc `form_invalid` / `self.get(...)`.
- **Tác dụng phụ:** tạo hoặc sửa `Submission`, câu trả lời, `Resource`, slot WIP; gửi thư khi thêm diễn giả; ghi `ActivityLog`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form diễn giả mới có mặt nhưng không hợp lệ: `form_invalid` (dòng 677–679).
  - **R2.** Form câu hỏi không hợp lệ: báo lỗi và render lại (dòng 680–682).
  - **R3.** Bài đã tồn tại và formset tài nguyên không hợp lệ: báo lỗi và render lại (dòng 683–685).
  - **R4.** Bài đã tồn tại: lấy dữ liệu cũ của bài và câu trả lời để ghi nhật ký (dòng 690–693).
  - **R5.** Bài mới: gọi `create_submission` với `orga=True` và tags. `SubmissionError`: báo lỗi, đặt `object=None`, `form_invalid` (dòng 697–708). Thành công: chuyển tới trang thành công (dòng 709–710).
  - **R6.** Bài đã tồn tại: lưu bằng lớp cha, không ghi nhật ký tự động (dòng 711–713).
  - **R7.** Có thông tin lịch (`scheduling_kwargs` khác `None`): đặt slot WIP (dòng 714–715).
  - **R8.** Lưu câu trả lời (dòng 716).
  - **R9.** Bài mới có dữ liệu diễn giả: thêm diễn giả. `SendMailException`: báo lỗi nhưng vẫn tiếp tục (dòng 718–723).
  - **R10.** Bài đã tồn tại có formset: lưu formset tài nguyên (dòng 724–727).
  - **R11.** Có thông báo theo quyền: báo thành công (dòng 729–730).
  - **R12.** Bài đã tồn tại và có thay đổi (form, câu trả lời hoặc formset): ghi nhật ký `pretalx.submission.update` (dòng 732–745).
- **Trường hợp biên:** bài mới không ghi nhật ký ở R12. Bài mới gặp `SubmissionError` không lưu câu trả lời.

---

### #122 `serialize_slot` — `schedule.py:243-277` (CC 9)

- **Mục đích:** Chuyển một slot lịch thành dict JSON cho giao diện ban tổ chức. Slot không có bài thì chỉ trả dữ liệu giờ nghỉ.
- **Đầu vào:** `slot`, `warnings=None`.
- **Đầu ra:** dict.
- **Quy tắc nghiệp vụ:**
  - **R1.** Dữ liệu nền lấy từ `serialize_break(slot)` (dòng 244).
  - **R2.** Slot không có bài: trả dữ liệu nền (dòng 277).
  - **R3.** Có bài: dựng dict bài gồm tiêu đề, diễn giả đã sắp xếp (tên hiển thị), loại bài, track (tên và màu, hoặc `None`), trạng thái, mô tả, tóm tắt, ghi chú, thời lượng (lấy thời lượng bài, nếu không có thì thời lượng mặc định của loại bài), ngôn ngữ, cờ không ghi hình, phòng (pk hoặc `None`), giờ bắt đầu, giờ kết thúc, URL, và cảnh báo (dòng 246–275).
  - **R4.** Giờ bắt đầu là `slot.local_start.isoformat()` khi `slot.start` có giá trị, không thì `None`. Giờ kết thúc là `slot.local_end.isoformat()` khi `slot.end` có giá trị, không thì `None` (dòng 271–272).
  - **R5.** Kết quả là gộp `base_data` với `submission_data`, dữ liệu bài ghi đè khóa trùng (dòng 276).

---

### #144 `TalkUpdate.patch` — `schedule.py:385-415` (CC 8)

- **Mục đích:** Cập nhật vị trí slot (thời gian, phòng, thời lượng) hoặc bỏ slot khỏi lịch, trả về slot đã serialize kèm cảnh báo.
- **Đầu vào:** `request.body` là JSON có `start`, `end`, `duration`, `room`, `title`.
- **Đầu ra:** `JsonResponse`.
- **Ngoại lệ:** `ValueError` từ `fromisoformat` hoặc `int` nếu dữ liệu sai (không được bắt ở đây).
- **Tác dụng phụ:** `move_slot` hoặc `unschedule_slot`; có thể sửa mô tả talk không có bài; đặt công việc nền cập nhật thay đổi lịch.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `start`: chọn phòng từ `room` hoặc phòng hiện tại (dòng 388–389).
  - **R2.** Phòng không nằm trong danh sách phòng hiển thị: 400 với "Room unavailable." (dòng 390–392).
  - **R3.** Di chuyển slot tới `start`, với `end` và `duration` nếu có (dòng 393–399).
  - **R4.** Slot không có bài và `title` không rỗng: đặt mô tả là `title` và lưu (dòng 400–404).
  - **R5.** Không có `start`: bỏ slot khỏi lịch (dòng 406–407).
  - **R6.** Tính cảnh báo của slot theo cấu hình có lịch hẹn không (dòng 409–410).
  - **R7.** Đặt công việc nền cập nhật thay đổi lịch chưa phát hành (dòng 411–413).
  - **R8.** Trả slot đã serialize kèm cảnh báo (dòng 415).
- **Trường hợp biên:** không có `start` thì `end`, `duration`, `room` bị bỏ qua. Slot không có bài và không có `title` không đổi mô tả.

---

### #172 `TalkList.post` — `schedule.py:311-338` (CC 7)

- **Mục đích:** Tạo một slot mới (mặc định là giờ nghỉ) trong lịch WIP.
- **Đầu vào:** `request.body` JSON có `start`, `end`, `duration`, `room`, `slot_type`, `title`.
- **Đầu ra:** `JsonResponse` giờ nghỉ đã serialize, hoặc 400.
- **Quy tắc nghiệp vụ:**
  - **R1.** Giờ bắt đầu lấy từ `start` nếu có, nếu không dùng giờ bắt đầu sự kiện (dòng 313–317).
  - **R2.** Giờ kết thúc và thời lượng lấy từ dữ liệu nếu có (dòng 318–319).
  - **R3.** `room` có thể là số hoặc dict có `id`. Tìm phòng hiển thị theo `pk` (dòng 320–323).
  - **R4.** Không có phòng: 400 "Room unavailable." (dòng 324–325).
  - **R5.** Tạo slot trong lịch WIP với `slot_type` (mặc định `"break"`) và mô tả từ `title` (dòng 326–334).
  - **R6.** Đặt công việc nền cập nhật thay đổi lịch chưa phát hành (dòng 335–337).
  - **R7.** Trả giờ nghỉ đã serialize (dòng 338).

---

### #190 `HtmlExportDownloadView.get` — `exports.py:368-376` (CC 6)

- **Mục đích:** Phục vụ file HTML đã xuất trước đó nếu còn, nếu không thì bắt đầu xuất bất đồng bộ.
- **Đầu ra:** `HttpResponse` phục vụ file cache, hoặc kết quả `handle_async_download`.
- **Tác dụng phụ:** xóa khóa cache `schedule_export_cached_file` nếu file không còn.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nếu GET có `async_id` hoặc `cached_file` thì bỏ qua cache, chuyển tới xử lý bất đồng bộ (dòng 369, 376).
  - **R2.** Không có các tham số đó: lấy id file cache từ cache sự kiện (dòng 370–371).
  - **R3.** Có id và `CachedFile` tồn tại với file: phục vụ file đó (dòng 372–374).
  - **R4.** Có id nhưng file không tồn tại: xóa khóa cache (dòng 375).

---

### #217 `ScheduleAvailabilities.get` — `schedule.py:358-371` (CC 5)

- **Mục đích:** Trả JSON về thời gian rảnh của các phòng hiển thị và của các diễn giả trong lịch WIP, để giao diện ban tổ chức kiểm tra xung đột.
- **Đầu ra:** `JsonResponse` `{"talks": ..., "rooms": ...}`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi phòng hiển thị: danh sách thời gian rảnh đầy đủ, serialize không có `allDay`/ID (dòng 361–364).
  - **R2.** Với mỗi bài trong lịch WIP, lấy thời gian rảnh đã gộp của diễn giả (dòng 365–370).
  - **R3.** Trả dict JSON (dòng 371).

---

### #218 `SubmissionContent._formset` (cached_property) — `submission.py:576-596` (CC 5)

- **Mục đích:** Dựng formset tài nguyên của bài.
- **Đầu ra:** `BaseModelFormSet` gắn với tài nguyên, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tài nguyên không được bật: `None` (dòng 577–578).
  - **R2.** Dựng formset inline cho `Resource` với `ResourceForm`, cho phép xóa, không có form thêm sẵn (dòng 579–586).
  - **R3.** Dữ liệu POST và file chỉ gắn khi yêu cầu là POST (dòng 588–589).
  - **R4.** Queryset là tài nguyên của bài nếu có bài, nếu không là queryset rỗng. Prefix `resource` (dòng 590–595).

---

### #250 `Anonymise.form_valid` — `submission.py:888-897` (CC 4)

- **Mục đích:** Lưu trạng thái ẩn danh của bài và chuyển tới bài tiếp theo chưa ẩn danh nếu được yêu cầu.
- **Đầu ra:** `redirect`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bài đã ẩn danh: thông báo "anonymisation has been updated". Chưa ẩn danh: thông báo "now marked as anonymised" (dòng 889–892).
  - **R2.** Lưu form (dòng 893), báo thành công (dòng 894).
  - **R3.** `action == "next"` và có bài chưa ẩn danh tiếp theo: chuyển tới trang ẩn danh của bài đó (dòng 895–896).
  - **R4.** Các trường hợp còn lại: chuyển tới trang ẩn danh của bài hiện tại (dòng 897).

---

### #294 `RoomHide.perform_action` — `schedule.py:550-558` (CC 3)

- **Mục đích:** Ẩn phòng khỏi trang công khai, có ghi nhật ký.
- **Quy tắc nghiệp vụ:**
  - **R1.** `hide_room` thành công: báo "The room has been hidden." (dòng 557–558).
  - **R2.** `hide_room` ném `ValidationError` (phòng đang được dùng): báo lỗi `ROOM_IN_USE_ERROR` (dòng 555–556).

---

### #295 `SpeakerCreate.form_valid` — `speaker.py:81-91` (CC 3)

- **Mục đích:** Tạo diễn giả mới từ form ban tổ chức.
- **Đầu ra:** `redirect`, hoặc `form_invalid`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form không có dữ liệu diễn giả: chuyển về danh sách diễn giả, không tạo gì (dòng 82–83).
  - **R2.** Tạo diễn giả trong giao dịch nguyên tử (dòng 84–86). `SendMailException`: thêm lỗi vào form rồi `form_invalid` (dòng 87–89).
  - **R3.** Thành công: báo "The speaker has been created." và chuyển tới trang diễn giả (dòng 90–91).

---

### #296 `SubmissionDelete.action_text` (property) — `submission.py:337-346` (CC 3)

- **Mục đích:** Nội dung cảnh báo trong hộp xác nhận xóa bài.
- **Đầu ra:** chuỗi đã dịch.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bài có slot trong lịch hiện tại: cảnh báo rằng các slot cũng sẽ bị xóa và gợi ý đặt trạng thái "withdrawn" (dòng 338–345).
  - **R2.** Không có slot: cảnh báo xóa mặc định (dòng 346).

---

### #297 `SubmissionSpeakersReorder.post` — `submission.py:421-431` (CC 3)

- **Mục đích:** Sắp lại thứ tự diễn giả của bài theo danh sách vai trò gửi lên.
- **Đầu ra:** `HttpResponse` 204 khi thành công, 400 khi lỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** `order` rỗng hoặc vắng mặt: 400 (dòng 422–424).
  - **R2.** Gọi `reorder_speakers` với danh sách id vai trò tách từ `order` theo dấu phẩy (dòng 425–428).
  - **R3.** `ValueError`: 400 (dòng 429–430).
  - **R4.** Thành công: 204 (dòng 431).

---

### #373 `TableExportView.get_queryset` — `exports.py:58-64` (CC 2)

- **Mục đích:** Danh sách xuất đã lưu, chỉ gồm các bảng người dùng được phép xuất.
- **Đầu ra:** queryset `table_exports`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tập tên lớp bảng mà người dùng được phép xuất (dòng 60–63).
  - **R2.** Lọc `table_exports` theo tên bảng trong tập đó (dòng 64).

---

### #374 `TableExportView.table_picker_form` (cached_property) — `exports.py:91-94` (CC 2)

- **Mục đích:** Form chọn bảng để xuất.
- **Đầu ra:** `TablePickerForm` hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đã có lớp bảng xuất cố định: `None` (dòng 92–93).
  - **R2.** Còn lại: form chọn với các lựa chọn xuất (dòng 94).

---

### #375 `ExportDownloadMixin.get_async_download_filename` — `exports.py:205-210` (CC 2)

- **Mục đích:** Tên file tải về cho bản xuất bất đồng bộ.
- **Đầu ra:** chuỗi `<slug_sự_kiện>_<tên>_<thời_điểm>.<phần_mở_rộng>`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tên lấy từ `get_export_name()` đã slugify, mặc định `"export"` nếu rỗng (dòng 206).
  - **R2.** Thời điểm theo múi giờ sự kiện, định dạng `%Y-%m-%d_%H-%M` (dòng 207).
  - **R3.** Phần mở rộng lấy từ `serializer.extension` (dòng 208–209).

---

### #378 `SpeakerDetail.mails` (cached_property) — `speaker.py:162-170` (CC 2)

- **Mục đích:** Danh sách thư đã gửi cho diễn giả, hiển thị trên trang chi tiết.
- **Đầu ra:** queryset `queued_mails`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có quyền xem lịch sử: queryset rỗng (dòng 163–164).
  - **R2.** Còn lại: thư đã gửi (`SENT`) gửi tới diễn giả này, loại trùng, sắp xếp theo thời điểm gửi giảm dần (dòng 165–169).

---

### #379 `SpeakerInvite.get_object` — `speaker.py:276-280` (CC 2)

- **Mục đích:** Chỉ cho mời diễn giả chưa có tài khoản.
- **Đầu ra:** đối tượng diễn giả.
- **Ngoại lệ:** `Http404` khi diễn giả đã có tài khoản (dòng 278–279).

---

### #380 `SubmissionDelete.action_object_name` (property) — `submission.py:331-334` (CC 2)

- **Mục đích:** Tên bài hiển thị trong hộp xác nhận xóa.
- **Đầu ra:** tiêu đề bài hoặc chuỗi rỗng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Dùng hộp xác nhận: trả tiêu đề bài (dòng 332–333).
  - **R2.** Còn lại: chuỗi rỗng (dòng 334).

## Đợt 8 — `common/views/generic.py` và `mixins.py` (17 unit trong mẫu 400)

Nguồn mã: `src/pretalx/common/views/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #62 `FormLoggingMixin.form_valid` — `generic.py:134-168` (CC 13)

- **Mục đích:** Lưu form và ghi nhật ký thay đổi (kèm dữ liệu cũ và mới) khi có thay đổi, trừ khi bỏ qua ghi nhật ký.
- **Đầu vào:** `form`; `skip_logging=False`.
- **Đầu ra:** kết quả của `super().form_valid` hoặc `_save_form`.
- **Tác dụng phụ:** lưu đối tượng; ghi `ActivityLog`; có thể đặt thông báo thành công.
- **Quy tắc nghiệp vụ:**
  - **R1.** `_has_super` là `True` khi lớp cha có `form_valid` (dòng 135).
  - **R2.** `skip_logging`: gọi lớp cha nếu có, không thì `_save_form`, không ghi nhật ký (dòng 137–140).
  - **R3.** Đối tượng đã lưu trong DB (có `get_instance_data`, không đang thêm): lấy dữ liệu cũ từ bản ghi trong DB (dòng 143–149).
  - **R4.** Lưu form (dòng 151).
  - **R5.** Có thông báo theo hành động: báo thành công (dòng 153–155).
  - **R6.** Form có thay đổi và đối tượng có `log_action`: lấy dữ liệu mới nếu có `get_instance_data` (dòng 157–160).
  - **R7.** Chỉ đặt `old_data` và `new_data` khi cả hai khác `None` (dòng 162–165).
  - **R8.** Ghi nhật ký với hành động từ `get_log_action` (dòng 167).
- **Trường hợp biên:** đối tượng mới không có dữ liệu cũ, nên nhật ký không có `old_data`. Thông báo chỉ có khi hành động có trong `self.messages`.

---

### #63 `AsyncFileDownloadMixin._check_task_status` — `mixins.py:587-630` (CC 13)

- **Mục đích:** Kiểm tra tác vụ xuất file bất đồng bộ và trả về trạng thái tương ứng: đang chờ, thành công (cho tải về), hoặc thất bại.
- **Đầu vào:** `request`, `async_id`.
- **Đầu ra:** `render` các fragment HTMX, hoặc `_serve_cached_file`, hoặc `redirect`, hoặc `render` trang chờ.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy kết quả tác vụ; `is_ready` và `is_successful` lấy từ kết quả (dòng 588–590).
  - **R2.** Tác vụ xong và thành công: lấy `CachedFile` theo `result.result`. Lỗi `ValueError`/`ValidationError` thì không có file (dòng 592–598). Chỉ coi là thành công khi file tồn tại và `allowed_for_session` (dòng 599–603).
  - **R3.** Dựng ngữ cảnh gồm `async_id` và ngữ cảnh riêng của lớp (dòng 605).
  - **R4.** Yêu cầu HTMX và đã xong, thành công: fragment `success` với `download_url` (dòng 607–615).
  - **R5.** HTMX, đã xong, thất bại: fragment `error` với `back_url` (dòng 616–619).
  - **R6.** HTMX, chưa xong: fragment spinner chờ (dòng 620–622).
  - **R7.** Không phải HTMX, đã xong và thành công: phục vụ file (dòng 624–626).
  - **R8.** Không phải HTMX, đã xong và thất bại: báo "Export failed. Please try again." và chuyển về trang lỗi (dòng 627–628).
  - **R9.** Chưa xong: trang chờ (dòng 630).

---

### #139 `CRUDView.get_url_pattern` (classonlymethod) — `generic.py:629-640` (CC 8)

- **Mục đích:** Dựng mẫu URL cho từng hành động CRUD.
- **Đầu vào:** `url_base`, `action`.
- **Đầu ra:** chuỗi mẫu URL, hoặc `None` với hành động không được liệt kê.
- **Quy tắc nghiệp vụ:**
  - **R1.** `list`: `<base>/` (dòng 630–631).
  - **R2.** `create`: `<base>/new/` (dòng 632–633).
  - **R3.** Các hành động còn lại cần khóa: `<base>/<converter:lookup_field>` (dòng 634).
  - **R4.** `detail`, hoặc `update` khi `detail_is_update`: `<base>/<khóa>/` (dòng 635–636).
  - **R5.** `update` khác: `<base>/<khóa>/edit/` (dòng 637–638).
  - **R6.** `delete`: `<base>/<khóa>/delete/` (dòng 639–640).
  - **R7.** Hành động khác: `None` (không có dòng `return` tương ứng).

---

### #161 `OrgaTableMixin.get_paginate_by` — `generic.py:672-686` (CC 7)

- **Mục đích:** Trả số dòng mỗi trang cho danh sách có bảng, để tránh phân trang kép.
- **Đầu ra:** số dòng mỗi trang, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `table_class` và chưa có `_table_page_size`: `None`, vì bảng tự phân trang (dòng 677–678).
  - **R2.** Có `_table_page_size` đã lưu: giới hạn bằng `_clamp_page_size` (dòng 679–680).
  - **R3.** Kết quả theo thứ tự ưu tiên: số yêu cầu trên URL, số đã lưu, `paginate_by`, `DEFAULT_PAGINATION` (dòng 681–685).

---

### #162 `OrgaTableMixin.get_table_pagination` — `generic.py:712-728` (CC 7)

- **Mục đích:** Quyết định có phân trang bảng hay không, và lưu số dòng mỗi trang người dùng chọn.
- **Đầu ra:** `bool`.
- **Tác dụng phụ:** lưu `tables.<tên>.page_size` vào tùy chọn của người dùng khi có yêu cầu.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bảng sắp xếp kéo thả: không phân trang (dòng 713–715).
  - **R2.** `paginate=0` khi đang in: không phân trang (dòng 716–717).
  - **R3.** Lấy kết quả từ lớp cha (dòng 718).
  - **R4.** Đang phân trang, người dùng đã đăng nhập và có số dòng trên URL: lưu số đó vào tùy chọn (dòng 719–727).
  - **R5.** Trả kết quả từ R3 (dòng 728).

---

### #163 `AsyncFileDownloadMixin.handle_async_download` — `mixins.py:548-566` (CC 7)

- **Mục đích:** Điểm vào cho tải file xuất bất đồng bộ: phục vụ file đã có, kiểm tra tác vụ đang chạy, hoặc bắt đầu tác vụ mới.
- **Đầu ra:** `HttpResponse` hoặc `redirect`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `cached_file`: tìm file. Hợp lệ (có file và đúng phiên) thì phục vụ (dòng 549–560).
  - **R2.** File không tồn tại hoặc không hợp lệ: báo "Export file not found." và chuyển về trang lỗi (dòng 561–562).
  - **R3.** Có `async_id`: kiểm tra trạng thái tác vụ (dòng 563–565).
  - **R4.** Không có cả hai: bắt đầu tải bất đồng bộ (dòng 566).

---

### #164 `AsyncTaskProgressMixin._check_task_progress` — `mixins.py:719-748` (CC 7)

- **Mục đích:** Hiển thị tiến độ tác vụ nền và chuyển hướng khi tác vụ xong.
- **Đầu vào:** `request` có `async_id`.
- **Đầu ra:** `htmx_redirect`, `redirect`, hoặc `render` fragment/trang tiến độ.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tác vụ xong và thành công: xử lý kết quả và lấy URL thành công (dòng 723–726).
  - **R2.** Tác vụ xong và thất bại: báo lỗi và lấy URL lỗi (dòng 727–729).
  - **R3.** Tác vụ xong: HTMX thì `htmx_redirect`, không thì `redirect` (dòng 731–733).
  - **R4.** Tác vụ chưa xong: ngữ cảnh gồm `async_id`, URL quay lại, tiêu đề (dòng 735–740).
  - **R5.** Trạng thái `PROGRESS` và thông tin là dict: thêm vào ngữ cảnh (dòng 741–742).
  - **R6.** HTMX: fragment tiến độ. Không phải: trang tiến độ (dòng 744–748).

---

### #238 `CRUDView.get_success_url` — `generic.py:455-460` (CC 4)

- **Mục đích:** Xác định URL chuyển tới sau khi lưu thành công.
- **Đầu ra:** URL.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `next_url`: dùng nó (dòng 456–457).
  - **R2.** Hành động `delete`, hoặc `detail_is_update`: về danh sách (dòng 458–459).
  - **R3.** Còn lại: chi tiết của đối tượng (dòng 460).

---

### #277 `OrgaTableMixin.get_queryset` — `generic.py:662-670` (CC 3)

- **Mục đích:** Dùng queryset cơ sở của lớp bảng nếu lớp đó ghi đè nó.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lớp bảng có `base_queryset` và không phải phương thức mặc định của `PretalxTable`: gọi với sự kiện và người dùng (dòng 664–669).
  - **R2.** Còn lại: queryset của lớp cha (dòng 670).

---

### #278 `ActionConfirmMixin.action_back_url` (property) — `mixins.py:435-441` (CC 3)

- **Mục đích:** URL quay lại của trang xác nhận thao tác.
- **Đầu ra:** URL.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có tham số `next`: dùng nó (dòng 436–437).
  - **R2.** Có tham số `back`: dùng nó (dòng 438–439).
  - **R3.** Mặc định: đi lên một cấp của đường dẫn hiện tại (dòng 440–441).

---

### #279 `ActionConfirmMixin.get_context_data` — `mixins.py:449-458` (CC 3)

- **Mục đích:** Thêm nội dung và nút cho trang xác nhận thao tác.
- **Đầu ra:** dict ngữ cảnh.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi thuộc tính `action_text`, `action_title`, `action_object_name`: nếu là hàm thì gọi, không thì lấy giá trị (dòng 451–453).
  - **R2.** Nút phụ là nút quay lại (dòng 454).
  - **R3.** Nút chính có màu và nhãn xác nhận của lớp (dòng 455–457).

---

### #343 `CreateOrUpdateView.get_log_action` — `generic.py:190-191` (CC 2)

- **Mục đích:** Hành động nhật ký cho lần lưu.
- **Đầu ra:** `".create"` hoặc `".update"`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `permission_action == "create"`: `.create`. Còn lại: `.update` (dòng 191).

---

### #344 `CRUDView.permission_object` (cached_property) — `generic.py:520-523` (CC 2)

- **Mục đích:** Đối tượng dùng để kiểm tra quyền.
- **Đầu ra:** đối tượng quyền.
- **Quy tắc nghiệp vụ:**
  - **R1.** `is_generic`: lấy đối tượng quyền chung (dòng 521–522).
  - **R2.** Còn lại: lấy đối tượng quyền riêng của lớp (dòng 523).

---

### #345 `CRUDView.get_back_button` — `generic.py:540-541` (CC 2)

- **Mục đích:** Tạo nút quay lại cho trang CRUD.
- **Đầu ra:** nút.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đích là `next_url`, nếu không có thì trang danh sách (dòng 541).

---

### #346 `OrgaTableMixin._clamp_page_size` — `generic.py:688-693` (CC 2)

- **Mục đích:** Giới hạn số dòng mỗi trang trong ngưỡng cho phép.
- **Đầu vào:** `size`.
- **Đầu ra:** số đã giới hạn.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có giới hạn tối đa (`max_page_size`, mặc định `settings.MAX_PAGINATION_LIMIT`): trả `min(giới_hạn, size)` (dòng 689–692).
  - **R2.** Không có giới hạn: trả `size` (dòng 693).

---

### #347 `OrgaTableMixin.get_table_kwargs` — `generic.py:704-710` (CC 2)

- **Mục đích:** Thêm sự kiện, người dùng và bộ lọc vào tham số khởi tạo bảng.
- **Đầu ra:** dict tham số.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy tham số của lớp cha, thêm `event` và `user` từ request, mặc định `None` (dòng 705–707).
  - **R2.** Có `filterset`: thêm vào tham số (dòng 708–709).

---

### #348 `Filterable.filterset` (cached_property) — `mixins.py:84-94` (CC 2)

- **Mục đích:** Tạo bộ lọc bảng từ tham số GET.
- **Đầu ra:** `TableFilterSet`, hoặc `None` khi không có bộ lọc nào.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có bộ lọc: `None` (dòng 86–88).
  - **R2.** Có bộ lọc: dựng `TableFilterSet` với dữ liệu GET, ngữ cảnh, và `form_id` theo tên bảng lọc (dòng 89–93).

## Đợt 9 — `common/forms/` (19 unit trong mẫu 400)

Nguồn mã: `src/pretalx/common/forms/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #11 `TableExportForm.__init__` — `exports.py:27-105` (CC 24)

- **Mục đích:** Dựng form xuất bảng: tùy chọn lưu xuất, tên, định dạng, tùy chọn của từng định dạng, bộ lọc, cột, thứ tự và form ưu tiên cột.
- **Đầu vào:** `event`, `user`, `table_class` (bắt buộc từ khóa); `table=None`, `require_name=False`, `can_save=False`, `form_id=""`.
- **Tác dụng phụ:** thêm các trường `save`, `serializer`, và trường tùy chọn `<định_dạng>_<tên>`; đặt `self.table`, `self.filterset`, `self.columns`, `self.ordering`, `self.columns_form`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Thêm trường `save` khi không bắt buộc đặt tên và được phép lưu (dòng 43–50).
  - **R2.** Xác định có đang lưu không: trường `save` có mặt, form đã gắn dữ liệu và giá trị `save` được gửi lên (dòng 51–56).
  - **R3.** Trường `name` bắt buộc khi: bắt buộc đặt tên, hoặc form chưa gắn dữ liệu, hoặc đang lưu (dòng 57).
  - **R4.** Trường `serializer` có các định dạng của sự kiện, mặc định là định dạng đã lưu hoặc `csv` (dòng 58–67).
  - **R5.** Với mỗi định dạng, thêm các tùy chọn của nó. Có giá trị đã lưu hợp lệ thì dùng làm giá trị khởi tạo. Khi form gắn dữ liệu và định dạng được gửi không phải định dạng này, tùy chọn không bắt buộc (dòng 71–84).
  - **R6.** Bảng: dùng `table` truyền vào, hoặc dựng bảng mới (dòng 86–87). `from_list_url` đúng khi gắn dữ liệu có `filters`. `fresh_config` đúng khi chưa gắn dữ liệu và chưa có bản ghi (dòng 88–89).
  - **R7.** Bộ lọc chỉ dựng khi `table is None` hoặc form đã gắn dữ liệu. Bộ lọc áp dữ liệu lọc, và áp giá trị khởi tạo khi `from_list_url` hoặc `fresh_config` (dòng 93–100).
  - **R8.** Tính cột, thứ tự, và form ưu tiên cột (dòng 101–104).
- **Trường hợp biên:** bảng trực tiếp (`table` truyền vào) không dựng bộ lọc khi form chưa gắn dữ liệu.

---

### #16 `TablePreferencesForm.__init__` — `tables.py:25-90` (CC 21)

- **Mục đích:** Dựng dữ liệu ưu tiên cột và sắp xếp của bảng: cột hiển thị, cột ẩn, lựa chọn sắp xếp, các mức sắp xếp và cột mặc định.
- **Đầu vào:** `table` (bắt buộc từ khóa); `export=False`, `selected=None`, `ordering=None`.
- **Ngoại lệ:** `ValueError` khi không có `table` (dòng 28–29).
- **Tác dụng phụ:** đặt `shown_columns`, `hidden_columns`, `sort_choices`, `sort_levels`, `default_columns`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi cột, bỏ qua nếu không cấu hình được (dòng 44–46).
  - **R2.** Mỗi cột có tên, nhãn, và thứ tự chuẩn. Cột hiển thị nếu có trong `selected`, hoặc theo `column.visible` khi `selected` là `None` (dòng 47–56).
  - **R3.** Cột sắp xếp được thì thêm vào lựa chọn sắp xếp, kèm cờ số (dòng 57–59).
  - **R4.** Nếu có `selected`: sắp cột hiển thị theo thứ tự đó. Cột ẩn sắp theo thứ tự chuẩn. Lựa chọn sắp xếp sắp theo nhãn (dòng 61–65).
  - **R5.** `ordering` là `None`: lấy thứ tự hiện tại của bảng. Có giá trị: chuyển thành danh sách `{column, direction}` (dòng 66–75).
  - **R6.** Chỉ giữ mức sắp xếp của cột số, tối đa `MAX_SORT_LEVELS` (dòng 76–80).
  - **R7.** Cột mặc định là `default_columns` của bảng, hoặc `Meta.fields`, hoặc danh sách cột hiển thị. Chỉ giữ tên đã biết (dòng 82–90).
- **Trường hợp biên:** cột không có trong `selected` được xếp vào danh sách ẩn.

---

### #30 `TableExportForm._get_columns` — `exports.py:139-161` (CC 17)

- **Mục đích:** Xác định các cột được chọn để xuất.
- **Đầu ra:** danh sách tên cột.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form gắn dữ liệu có `columns`: lấy danh sách đó (dòng 140–141).
  - **R2.** Có bản ghi đã lưu: lấy cột đã lưu (dòng 142–143).
  - **R3.** Bảng trực tiếp: lấy cột hiển thị của bảng (dòng 144–147).
  - **R4.** Có ưu tiên người dùng: lấy cột đã lưu trong ưu tiên (dòng 148–149).
  - **R5.** Còn lại: danh sách rỗng (dòng 150–151).
  - **R6.** Danh sách rỗng: dùng cột xuất mặc định của bảng (dòng 152–153).
  - **R7.** Chỉ giữ cột được phép xuất: không nằm trong `exempt_columns`, không bị `exclude_from_export`, và không phải `code` (dòng 154–161).

---

### #41 `ProfilePictureField.clean` — `fields.py:291-350` (CC 16)

- **Mục đích:** Kiểm tra và chuyển giá trị ảnh đại diện (giữ, xóa, chọn ảnh đã có, hoặc tải lên).
- **Đầu vào:** `value` (dict có `action` và `file`, hoặc giá trị khác); `initial=None`.
- **Đầu ra:** `None` (giữ), `False` (xóa), đối tượng `ProfilePicture`, hoặc `UploadedFile`.
- **Ngoại lệ:** `ValidationError` với các thông điệp tương ứng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Giá trị không phải dict: `None` (dòng 292–293).
  - **R2.** `action` mặc định `"keep"`. `keep`: bắt buộc thì phải có ảnh hiện tại, không thì lỗi "Please provide a profile picture!" (dòng 295–303).
  - **R3.** `remove`: bắt buộc thì lỗi; không bắt buộc thì trả `False` (dòng 305–310).
  - **R4.** `select_<pk>`: nếu chỉ cho tải lên thì lỗi "Invalid picture selection." (dòng 312–314). `pk` không phải số là lỗi (dòng 315–321). Ảnh không tồn tại hoặc không thuộc người dùng là lỗi (dòng 322–327). Thành công: trả ảnh đó.
  - **R5.** `upload`: không có file là lỗi "No file was uploaded." (dòng 330–331).
  - **R6.** Kiểm tra định dạng: phần mở rộng thuộc `IMAGE_EXTENSIONS` và kiểu MIME thuộc `ALLOWED_TYPES`. Không hợp lệ thì báo lỗi định dạng (dòng 332–341).
  - **R7.** Kích thước vượt `MAX_SIZE` là lỗi (dòng 342–348).
  - **R8.** Kiểm tra nội dung ảnh bằng `validate_image`, rồi trả file (dòng 349–350).
- **Trường hợp biên:** `action` không thuộc các giá trị trên và không bắt đầu bằng `select_`: không rơi vào nhánh nào, hàm kết thúc không có `return` (xem Ghi chú).

**Ghi chú.** Với `action` không rơi vào các nhánh đã liệt kê, hàm không trả về gì và không báo lỗi. Hàm trả `None` ngầm. Cần xác nhận đây là chủ ý.

---

### #44 `ProfilePictureWidget.get_context` — `widgets.py:747-786` (CC 15)

- **Mục đích:** Dựng ngữ cảnh render widget ảnh đại diện: hành động hiện tại, ảnh hiện tại, danh sách ảnh khác.
- **Đầu ra:** dict ngữ cảnh (đã cập nhật `context["widget"]`).
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy `widget_id` từ `attrs["id"]` hoặc `name` (dòng 749).
  - **R2.** Lấy `action` từ giá trị dict. Nếu là `None`, rỗng, `keep` hoặc `upload` thì: `upload` khi có tên file đã lưu, không thì `keep` (dòng 750–752).
  - **R3.** `remove`: ảnh hiện tại là `None` (dòng 754–755).
  - **R4.** `select_<pk>`: tìm ảnh khác có `pk` khớp. Nếu có: đặt làm ảnh hiện tại (chỉ các khóa `pk`, `url`, `thumbnail_url`), đánh dấu `is_current` cho danh sách (dòng 756–772).
  - **R5.** `stored_filename` chỉ có khi `action == "upload"` (dòng 773).
  - **R6.** `can_remove` đúng khi trường không bắt buộc và có ảnh hiện tại hoặc tên file đã lưu (dòng 779–782).
  - **R7.** Cập nhật ngữ cảnh widget với các giá trị trên và các tùy chọn ảnh (dòng 774–785).

---

### #70 `HierarkeyMixin.save` — `mixins.py:113-147` (CC 12)

- **Mục đích:** Lưu các giá trị đã thay đổi vào cài đặt của sự kiện (hierarkey), kể cả file tải lên và file bị xóa.
- **Tác dụng phụ:** xóa hoặc lưu file trong `default_storage`; đặt hoặc xóa khóa cài đặt.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi `save` của lớp cha (dòng 115).
  - **R2.** Với mỗi trường trong `hierarkey_fields`:
  - **R3.** File mới tải lên: xóa file cũ nếu có (lỗi `OSError` chỉ ghi log), lưu file mới theo tên đã tạo, và ghi giá trị vào cài đặt (dòng 119–131).
  - **R4.** Giá trị là `File` đã có (không đổi): bỏ qua (dòng 132–134).
  - **R5.** Trường là `FileField` và giá trị rỗng (file bị xóa): xóa file cũ rồi xóa khóa (dòng 135–143).
  - **R6.** Giá trị `None`: xóa khóa (dòng 144–145).
  - **R7.** Giá trị khác với giá trị hiện tại: ghi giá trị mới (dòng 146–147).
- **Trường hợp biên:** giá trị bằng giá trị đã lưu không ghi lại.

---

### #71 `ProfilePictureWidget.picture_options` (cached_property) — `widgets.py:700-745` (CC 12)

- **Mục đích:** Dựng danh sách ảnh hiện tại và ảnh khác của người dùng cho widget.
- **Đầu ra:** dict `{"current_picture": ..., "other_pictures": [...]}`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Ảnh hiện tại: có khi ảnh có avatar. Ảnh thumbnail là `default`, nếu không có thì dùng URL gốc (dòng 701–710).
  - **R2.** Danh sách ảnh khác: chỉ khi có người dùng và không ở chế độ chỉ tải lên (dòng 712–713).
  - **R3.** Lấy ảnh có avatar của người dùng, đếm số sự kiện mà ảnh được dùng, sắp theo thời điểm cập nhật giảm dần (dòng 714–722).
  - **R4.** Nhãn: 1 sự kiện thì tên sự kiện của diễn giả đầu tiên, nhiều sự kiện thì "N events", không có thì rỗng (dòng 727–734).
  - **R5.** Mỗi ảnh có `pk`, `url`, `thumbnail_url`, `label`, `is_current` (dòng 735–744).

---

### #115 `EnhancedSelectMixin.create_option` — `widgets.py:311-328` (CC 9)

- **Mục đích:** Thêm thuộc tính `data-description` và `data-color` cho lựa chọn trong ô chọn nâng cao.
- **Đầu ra:** dict lựa chọn.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi `create_option` của lớp cha (dòng 314–316).
  - **R2.** Giá trị có `instance`: thêm `data-description` nếu trường mô tả có nội dung (dòng 318–321), thêm `data-color` nếu trường màu có nội dung (dòng 322–325).
  - **R3.** Không có `instance` nhưng trường màu là hàm: thêm `data-color` bằng cách gọi hàm với giá trị (dòng 326–327).

---

### #151 `JsonSubfieldMixin.__init__` — `mixins.py:42-56` (CC 7)

- **Mục đích:** Gán giá trị khởi tạo của các trường con JSON từ đối tượng.
- **Đầu vào:** `obj` (từ khóa, tùy chọn).
- **Tác dụng phụ:** đặt `self.instance`; đặt `initial` của các trường con.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy `obj` từ kwargs (dòng 43).
  - **R2.** Form chưa có `instance`: dùng `obj`, hoặc `self.obj` nếu có (dòng 45–49).
  - **R3.** Với mỗi trường con và đường dẫn JSON của nó: nếu dữ liệu đã có khóa đó thì dùng giá trị đó (dòng 51–53). Không có: lấy giá trị mặc định của trường JSON trên model (dòng 54–56).

---

### #184 `TableExportForm._get_ordering` — `exports.py:163-170` (CC 6)

- **Mục đích:** Xác định thứ tự sắp xếp cho form xuất.
- **Đầu ra:** kết quả của `table.resolve_ordering`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form gắn dữ liệu có `ordering`: lấy danh sách đó (dòng 164–165).
  - **R2.** Có bản ghi đã lưu: lấy thứ tự đã lưu (dòng 166–167).
  - **R3.** Còn lại: lấy `ordering` trong giá trị khởi tạo, hoặc rỗng (dòng 168–169).

---

### #204 `I18nLabelMixin.id_for_label` — `widgets.py:230-241` (CC 5)

- **Mục đích:** Tạo id cho nhãn của trường đa ngôn ngữ, gắn với ngôn ngữ đầu tiên đang bật.
- **Đầu ra:** chuỗi id, hoặc rỗng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tìm vị trí của ngôn ngữ đầu tiên trong `locales` nằm trong `enabled_locales`, hoặc `None` (dòng 231–238).
  - **R2.** Không có `id_` hoặc không có ngôn ngữ nào bật: rỗng (dòng 239–240).
  - **R3.** Còn lại: `<id>_<vị_trí>` (dòng 241).

---

### #228 `AvailabilitiesField._parse_availabilities_json` — `fields.py:574-598` (CC 4)

- **Mục đích:** Phân tích chuỗi JSON thời gian rảnh và kiểm tra cấu trúc.
- **Đầu vào:** `jsonavailabilities` (chuỗi).
- **Đầu ra:** danh sách `availabilities`.
- **Ngoại lệ:** `ValidationError` với mã `invalid_json` hoặc `invalid_format`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không phân tích được JSON: lỗi `invalid_json` (dòng 575–582).
  - **R2.** Gốc không phải object: lỗi `invalid_format` (dòng 583–588).
  - **R3.** `availabilities` không phải danh sách: lỗi `invalid_format` (dòng 589–597).
  - **R4.** Trả danh sách `availabilities` (dòng 598).

---

### #229 `JsonSubfieldMixin._apply_json_subfields` — `mixins.py:58-67` (CC 4)

- **Mục đích:** Ghi giá trị đã làm sạch của các trường con vào các trường JSON của đối tượng.
- **Đầu ra:** tập các đường dẫn đã thay đổi.
- **Tác dụng phụ:** sửa thuộc tính JSON của `instance`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trường con không có trong `cleaned_data`: bỏ qua (dòng 61–62).
  - **R2.** Lấy dict JSON hiện tại, đặt giá trị mới, gán lại thuộc tính, và ghi nhận đường dẫn (dòng 63–66).
  - **R3.** Trả tập đường dẫn (dòng 67).

---

### #230 `TablePreferencesForm._is_configurable` — `tables.py:92-99` (CC 4)

- **Mục đích:** Cho biết một cột có được đưa vào form ưu tiên hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Cột thuộc `exempt_columns`: `False` (dòng 93–94).
  - **R2.** Đang xuất: cột được cấu hình khi không bị `exclude_from_export` và không phải `code` (dòng 96–98).
  - **R3.** Không xuất: cột được cấu hình khi không phải `export_only` (dòng 99).

---

### #269 `CssField.has_changed` — `fields.py:238-242` (CC 3)

- **Mục đích:** Cho biết giá trị CSS đã thay đổi so với giá trị ban đầu hay chưa.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trường bị vô hiệu hóa: `False` (dòng 239–240).
  - **R2.** Có file tải lên hoặc phần văn bản khác phần văn bản ban đầu: `True` (dòng 241–242).

---

### #270 `DateTimeField.to_python` — `fields.py:377-386` (CC 3)

- **Mục đích:** Chuyển giá trị thành `datetime` và kiểm tra không vượt phạm vi.
- **Đầu ra:** `datetime` hoặc `None`.
- **Ngoại lệ:** `ValidationError` "invalid" khi chuyển sang UTC gây `OverflowError` (dòng 381–385).
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi `to_python` của lớp cha (dòng 378).
  - **R2.** Kết quả khác `None`: thử đổi sang UTC để kiểm tra phạm vi (dòng 379–385).
  - **R3.** Trả kết quả (dòng 386).

---

### #271 `add_attribute` — `widgets.py:28-33` (CC 3)

- **Mục đích:** Thêm một lớp CSS vào thuộc tính HTML.
- **Đầu vào:** `attrs` (dict hoặc `None`), `attr` (tên thuộc tính), `css_class`.
- **Đầu ra:** dict thuộc tính.
- **Quy tắc nghiệp vụ:**
  - **R1.** `attrs` là `None` thì thành dict rỗng (dòng 29).
  - **R2.** Lấy giá trị hiện có, bỏ khoảng trắng, nối `css_class` với một dấu cách (dòng 30–31).
  - **R3.** Ghi lại thuộc tính đã bỏ khoảng trắng đầu cuối (dòng 32–33).
- **Trường hợp biên:** thuộc tính chưa có: kết quả là `css_class` (không có dấu cách thừa).

---

### #324 `ImageField.validate` — `fields.py:181-185` (CC 2)

- **Mục đích:** Kiểm tra ảnh khi có file tải lên mới.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi `validate` của lớp cha (dòng 182).
  - **R2.** Chỉ kiểm tra ảnh khi giá trị là `UploadedFile`, file đã lưu được bỏ qua (dòng 183–185).

---

### #325 `CssField.clean` — `fields.py:214-220` (CC 2)

- **Mục đích:** Làm sạch giá trị CSS và chỉ kiểm tra khi cần.
- **Đầu ra:** giá trị đã làm sạch.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đặt lại cờ `_needs_validation_tail` và gọi `clean` của lớp cha (dòng 215–216).
  - **R2.** Cờ được đặt trong quá trình làm sạch: gọi `validate` và `run_validators` (dòng 217–219).
  - **R3.** Trả giá trị (dòng 220).

## Đợt 10 — `submission/` (16 unit trong mẫu 400)

Nguồn mã: `src/pretalx/submission/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Bản này đã sửa theo kết quả đối chiếu với mã nguồn.

---

### #38 `Submission.editable` — `models/submission.py:353-393` (CC 17)

- **Mục đích:** Cho biết diễn giả có được phép sửa bài nộp lúc này hay không, theo trạng thái bài, hạn chót, mã truy cập và cờ tính năng.
- **Decorator:** `@cached_property`. Giá trị được tính một lần cho mỗi đối tượng. Để kiểm thử nhiều trạng thái, phải tạo đối tượng mới cho mỗi trường hợp.
- **Đầu ra:** `bool`, hoặc `None` (xem R7).
- **Quy tắc nghiệp vụ:**
  - **R1.** Bài chưa lưu (không truy cập được sự kiện): luôn sửa được (dòng 357–361).
  - **R2.** Hạn chót là hạn của loại bài, nếu không có thì hạn chung của CfP. `deadline_open` đúng khi không có hạn hoặc chưa qua hạn (dòng 362–363).
  - **R3.** Bài nháp: mã truy cập được tính khi bài có mã còn hiệu lực theo thời gian (dòng 371–375).
  - **R4.** Track yêu cầu mã truy cập hoặc loại bài yêu cầu mã, mà bài không có mã: không sửa được (dòng 376–379).
  - **R5.** Bài nháp còn lại: sửa được khi còn hạn hoặc có mã (dòng 383).
  - **R6.** Bài không phải nháp và cờ `speakers_can_edit_submissions` tắt: không sửa được (dòng 385–386).
  - **R7.** Bài đã nộp (`SUBMITTED`): trả `deadline_open or (event.active_review_phase and event.active_review_phase.speakers_can_change_submissions)` (dòng 388–392). Nếu không còn hạn và không có giai đoạn review đang hoạt động, biểu thức có thể trả `None` chứ không phải `False`.
  - **R8.** Các trạng thái còn lại: sửa được khi trạng thái thuộc `accepted_states` (dòng 393). Biểu thức này trả `bool`.
- **Trường hợp biên:**
  - Hạn chót là `None` được coi như còn mở.
  - Bài nháp có mã hết hiệu lực theo thời gian không được tính là có mã.
  - Bài đã nộp không còn hạn và không có giai đoạn review: kết quả là `None`. Test nên dùng `assert not ...` thay vì `assert ... is False`.

---

### #49 `set_submission_state` — `domain/submission.py:190-265` (CC 15)

- **Mục đích:** Chuyển trạng thái bài và lưu lại, kèm các tác dụng phụ: tín hiệu từ chối, xóa nổi bật khi từ chối, đồng bộ slot, ghi nhật ký, gửi thư quyết định.
- **Đầu vào:** `submission`, `new_state`; bắt buộc từ khóa `person`, `orga`, `from_pending`.
- **Ngoại lệ:** `SubmissionError` (lấy từ tín hiệu `before_submission_state_change`) khi có plugin từ chối.
- **Tác dụng phụ:** lưu bài, cập nhật slot, đăng ký hành động `on_commit` để làm mới lịch chưa phát hành, ghi nhật ký, gửi thư, gửi tín hiệu `submission_state_change`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trạng thái không đổi: chỉ xóa trạng thái chờ rồi thoát (dòng 208–210).
  - **R2.** Lần nộp đầu (chuyển từ nháp hoặc chưa có trạng thái sang `SUBMITTED`) không gửi tín hiệu từ chối (dòng 212–215).
  - **R3.** Không phải lần nộp đầu: gửi tín hiệu `before_submission_state_change`; có lỗi `SubmissionError` thì ném ra (dòng 216–222).
  - **R4.** Đặt trạng thái mới, xóa trạng thái chờ (dòng 224–225).
  - **R5.** Chuyển sang `REJECTED`, `CANCELED`, hoặc `WITHDRAWN`: xóa cờ nổi bật (dòng 227–233).
  - **R6.** Lưu các trường đã đổi, rồi đồng bộ slot (dòng 235–236).
  - **R7.** Trạng thái cũ hoặc mới thuộc `accepted_states`: đăng ký làm mới lịch chưa phát hành khi transaction commit (dòng 237–243).
  - **R8.** Không phải lần nộp đầu: ghi nhật ký với dữ liệu trạng thái cũ và trạng thái chờ (dòng 245–251).
  - **R9.** Từ chối, hoặc chấp nhận từ trạng thái khác `CONFIRMED`: gửi thư quyết định. Chuyển từ `CONFIRMED` sang `ACCEPTED` không gửi thư (dòng 252–258).
  - **R10.** Gửi tín hiệu `submission_state_change` với trạng thái cũ (bỏ qua khi cũ là nháp) (dòng 260–264).

---

### #66 `create_submission` — `domain/submission.py:36-103` (CC 13)

- **Mục đích:** Lưu bài mới và áp dụng các tác dụng phụ khi tạo: diễn giả, tags, ảnh, mã truy cập, lời mời, thư khởi đầu.
- **Đầu vào:** bắt buộc từ khóa `submission`, `user`; `orga=False`, `speakers=()`, `tags=()`, `invite_addresses=()`, `send_initial_mails=False`.
- **Đầu ra:** `submission`.
- **Ngoại lệ:** `SubmissionError` khi plugin từ chối trạng thái ban đầu.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trạng thái ban đầu không phải `SUBMITTED` hoặc `DRAFT`: gửi `before_submission_state_change`, ném lỗi nếu có plugin từ chối (dòng 67–80).
  - **R2.** Bài mới: lưu (dòng 81–82).
  - **R3.** Không phải nháp: gửi `submission_state_change` với trạng thái cũ `None` (dòng 83–86).
  - **R4.** Đồng bộ slot. Có tags: đặt tags (dòng 87–89).
  - **R5.** Thêm từng diễn giả, rồi ghi nhật ký `.create` (dòng 93–95). Ghi nhật ký riêng không tạo bản ghi `speakers.add`.
  - **R6.** Có ảnh: xử lý ảnh (dòng 96–97).
  - **R7.** Có mã truy cập và không phải nháp: đổi mã (dòng 98–99).
  - **R8.** Áp dụng lời mời (dòng 100).
  - **R9.** Có `send_initial_mails`: xếp hàng thư khởi đầu (dòng 101–102).
- **Trường hợp biên:** bài nháp không đổi mã truy cập ở R7, và không ghi nhật ký `.create` (việc này do `log_action` tự bỏ qua khi bài là nháp).

---

### #68 `Answer.answer_string` — `models/question.py:533-556` (CC 13)

- **Mục đích:** Chuỗi hiển thị của câu trả lời theo kiểu câu hỏi.
- **Đầu ra:** `str`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểu `number`, `string`, `text`, `url`: trả `answer` hoặc chuỗi rỗng (dòng 534–535).
  - **R2.** Kiểu `boolean`: "Yes" khi đúng, "No" khi sai, chuỗi rỗng khi không có (dòng 536–541).
  - **R3.** Kiểu `date`: định dạng ngày ngắn (dòng 542–546).
  - **R4.** Kiểu `datetime`: gắn múi giờ sự kiện nếu chưa có, đổi sang múi giờ sự kiện, định dạng ngày giờ ngắn (dòng 547–551).
  - **R5.** Lỗi `ValueError` hoặc `OverflowError` khi phân tích ngày: trả `answer` gốc (dòng 552–553).
  - **R6.** Kiểu `file`: URL của file, hoặc rỗng (dòng 554–555).
  - **R7.** Các kiểu còn lại (chọn từ danh sách): nối nội dung các lựa chọn bằng ", " (dòng 556).

---

### #83 `available_submission_types_for_submitter` — `domain/submission.py:685-724` (CC 12)

- **Mục đích:** Danh sách loại bài người nộp được chọn khi tạo hoặc sửa.
- **Đầu vào:** `event`; bắt buộc từ khóa `access_code=None`, `instance=None`.
- **Đầu ra:** `(queryset loại bài, restricted_by_access_code)`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bài đã tồn tại mà không còn ở `SUBMITTED`, hoặc CfP đã đóng: chỉ trả loại bài hiện tại, không bị giới hạn bởi mã (dòng 696–701).
  - **R2.** Mã truy cập có loại bài riêng: chỉ các loại đó, và đánh dấu bị giới hạn bởi mã (dòng 703–706).
  - **R3.** Mã truy cập không có loại bài riêng: các loại không yêu cầu mã (dòng 707–712).
  - **R4.** Không có mã: các loại không yêu cầu mã. Nếu hạn chung còn mở hoặc chưa đặt, bỏ loại đã quá hạn riêng. Nếu hạn chung đã qua, chỉ giữ loại còn hạn riêng (dòng 713–720).
  - **R5.** Bài đã tồn tại: thêm loại hiện tại vào tập, để lựa chọn cũ không mất khi qua hạn (dòng 722–723).
  - **R6.** Trả queryset loại bài và cờ giới hạn bởi mã (dòng 724).

---

### #146 `reorder_speakers` — `domain/submission.py:526-550` (CC 8)

- **Mục đích:** Sắp lại vị trí các vai trò diễn giả của bài và ghi nhật ký nếu thứ tự thay đổi.
- **Đầu vào:** `submission`; bắt buộc từ khóa `role_ids`; `person=None`, `orga=True`.
- **Ngoại lệ:** `ValueError` khi có id vai trò không thuộc bài (dòng 533).
- **Tác dụng phụ:** cập nhật `position` của các `SpeakerRole`; ghi nhật ký `pretalx.submission.speakers.reorder`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy các vai trò của bài và tạo ánh xạ theo pk (dòng 527–529). Ghi lại thứ tự cũ dưới dạng danh sách tên hiển thị (dòng 528).
  - **R2.** Với mỗi vị trí, pk phải thuộc bài. Không thuộc thì ném `ValueError` (dòng 531–533). Vai trò được gán vị trí theo chỉ số (dòng 534).
  - **R3.** Lưu trường `position` của tất cả vai trò (dòng 535).
  - **R4.** Tạo thứ tự mới theo danh sách `role_ids` (dòng 537–541).
  - **R5.** Thứ tự không đổi: thoát, không ghi nhật ký (dòng 542–543).
  - **R6.** Thứ tự đổi: ghi nhật ký với thứ tự cũ và mới (dòng 544–549).

---

### #198 `Submission.active_resources` — `models/submission.py:636-643` (CC 6)

- **Mục đích:** Danh sách tài nguyên đang dùng của bài, sắp theo liên kết.
- **Decorator:** `@cached_property`. Giá trị được cache trên đối tượng.
- **Đầu ra:** danh sách `Resource`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Giữ tài nguyên có liên kết, hoặc có file mà tên file không phải `"None"` (dòng 637–641).
  - **R2.** Sắp theo liên kết, rỗng coi như `""` (dòng 642).

---

### #199 `Submission.requires_signup` — `models/submission.py:684-694` (CC 6)

- **Mục đích:** Cho biết bài có yêu cầu khán giả đăng ký hay không, theo thứ tự ưu tiên.
- **Decorator:** `@cached_property`. Giá trị được cache trên đối tượng.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có giá trị đã annotate sẵn: dùng giá trị đó (dòng 685–687).
  - **R2.** Bài có cờ riêng `attendee_signup_required` khác `None`: dùng cờ đó (dòng 688–689).
  - **R3.** Tính `track_requires` = bài có track và track yêu cầu đăng ký (dòng 690).
  - **R4.** Chưa có loại bài: trả `track_requires` (dòng 691–693).
  - **R5.** Còn lại: `track_requires` hoặc loại bài yêu cầu đăng ký (dòng 694).

---

### #254 `set_pending_state` — `domain/submission.py:407-419` (CC 4)

- **Mục đích:** Đặt trạng thái chờ cho bài (dùng khi chờ xác nhận).
- **Đầu vào:** `submission`, `new_state`.
- **Ngoại lệ:** `SubmissionError` khi trạng thái chờ trùng trạng thái hiện tại (dòng 408–411).
- **Tác dụng phụ:** lưu `pending_state`; đồng bộ slot khi có chuyển đổi liên quan đến trạng thái được chấp nhận.
- **Quy tắc nghiệp vụ:**
  - **R1.** `new_state` bằng trạng thái hiện tại: ném `SubmissionError` (dòng 408–411).
  - **R2.** Lưu trạng thái chờ mới (dòng 412–414).
  - **R3.** Trạng thái chờ cũ hoặc mới thuộc `accepted_states`: đồng bộ slot (dòng 415–419).

---

### #308 `ReviewScoreCategory.clean` — `models/review.py:60-65` (CC 3)

- **Mục đích:** Kiểm tra khi hạng mục điểm bị đổi thành độc lập.
- **Ngoại lệ:** `ValidationError` từ `validate_non_independent_category_remains` (dòng 65).
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi `clean` của lớp cha (dòng 61).
  - **R2.** Hạng mục là độc lập và đã tồn tại trong DB: kiểm tra còn ít nhất một hạng mục không độc lập (dòng 62–65).

---

### #309 `Submission.integer_uuid` — `models/submission.py:508-529` (CC 3)

- **Mục đích:** Đổi mã bài thành số nguyên không âm, dùng khi nhập sang Engelsystem.
- **Decorator:** `@cached_property`. Giá trị được cache trên đối tượng.
- **Đầu ra:** `int`.
- **Ngoại lệ:** `KeyError` khi mã có ký tự không thuộc bảng ký tự (dòng 528: `table[char]`).
- **Quy tắc nghiệp vụ:**
  - **R1.** Bảng ký tự là `code_charset` cộng với các chữ số `1,2,4,5,6,0` để tương thích dữ liệu frab (dòng 513–521).
  - **R2.** Đổi mã sang số theo cơ số bằng độ dài bảng, từ trái sang phải (dòng 525–528).
- **Trường hợp biên:** mã có ký tự ngoài bảng ký tự gây `KeyError`. Mã rỗng cho `0`.
- **Ghi chú:** theo chú thích trong mã, mã 6 ký tự với bảng 34 ký tự cho giá trị tối đa khoảng 2^30.52, vừa với số nguyên 32 bit có dấu. Ràng buộc này không được kiểm tra trong code.

---

### #396 `CfP.tag_limits` (property) — `models/cfp.py:208-210` (CC 2)

- **Mục đích:** Giới hạn số tag tối thiểu và tối đa của CfP.
- **Decorator:** `@property`.
- **Đầu ra:** tuple `(min, max)`, có thể là `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy cấu hình trường `tags`, nếu không có thì dùng mặc định (dòng 209).
  - **R2.** Trả `min` và `max` của cấu hình (dòng 210).

---

### #397 `SubmissionType.default_duration_display` (property) — `models/type.py:87-91` (CC 2)

- **Mục đích:** Nhãn hiển thị của thời lượng mặc định loại bài.
- **Decorator:** `@property`.
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có thời lượng mặc định: chuỗi rỗng (dòng 88–89).
  - **R2.** Có: "<nhãn viết hoa chữ đầu>: <thời lượng dễ đọc>" (dòng 90–91).

---

### #398 `reviewer_can_create_tags` — `submission/rules.py:12-17` (CC 2)

- **Mục đích:** Quy tắc quyền: reviewer được tạo tag khi giai đoạn review hiện tại cho phép.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có giai đoạn review đang bật và giai đoạn đó có `can_tag_submissions == "create_tags"`: `True`, không thì `False` (dòng 14–16).

---

### #399 `can_be_removed` — `submission/rules.py:81-82` (CC 2)

- **Mục đích:** Quy tắc quyền: bài có được xóa khỏi danh sách hay không.
- **Đầu ra:** giá trị của biểu thức `and`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đối tượng rỗng (falsy): trả đối tượng đó, không phải `bool` (dòng 82).
  - **R2.** Có đối tượng: đúng khi trạng thái khác `DRAFT` (dòng 82).

---

### #400 `can_view_reviewer_names` — `submission/rules.py:114-118` (CC 2)

- **Mục đích:** Quy tắc quyền: cho xem tên reviewer hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có giai đoạn review đang bật và giai đoạn đó có `can_see_reviewer_names`: `True`, không thì `False` (dòng 115–117).

## Đợt 11 — `schedule/` (22 unit trong mẫu 400)

Nguồn mã: `src/pretalx/schedule/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #4 `build_widget_data` — `interfaces/widget.py:9-145` (CC 29)

- **Mục đích:** Dựng dữ liệu JSON cho widget lịch công khai: các bài, track, tag, phòng, diễn giả.
- **Đầu vào:** `schedule`; `all_talks=False`, `filter_updated=None`, `all_rooms=False`, `include_blockers=False`.
- **Đầu ra:** dict gồm `talks`, `version`, `schedule_id`, `timezone`, `event_start`, `event_end`, `tracks`, `tags`, `rooms`, `speakers`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chọn slot: `all_talks` lấy tất cả, không thì chỉ slot hiển thị (dòng 16–18).
  - **R2.** Không `include_blockers`: loại slot chặn (dòng 19–20).
  - **R3.** `filter_updated`: chỉ lấy slot cập nhật sau mốc đó (dòng 21–22).
  - **R4.** Nạp kèm bài, phòng, track, loại bài, diễn giả đã sắp xếp, tag; sắp theo thời điểm bắt đầu (dòng 23–37).
  - **R5.** Bật tính năng đăng ký khán giả: gắn trạng thái đăng ký cho slot (dòng 34–36).
  - **R6.** Danh sách phòng: tất cả phòng của lịch nếu `all_rooms`, không thì rỗng, rồi thêm phòng của các slot (dòng 38–39, 53–54).
  - **R7.** Với slot có bài: bỏ qua nếu bài không có thời lượng và slot không có cả giờ bắt đầu lẫn kết thúc (dòng 56–57). Thêm track, diễn giả, tag công khai.
  - **R8.** Dữ liệu slot có bài gồm mã, id, tiêu đề, tóm tắt, mã diễn giả, track, giờ theo múi giờ sự kiện, phòng, thời lượng, thời điểm cập nhật, ngôn ngữ, tag. Thêm `state` khi `all_talks`, `do_not_record` khi cấu hình cho phép, `signup_status` khi bật đăng ký (dòng 62–85).
  - **R9.** Slot không có bài (giờ nghỉ): dữ liệu gồm id, tiêu đề, giờ bắt đầu và kết thúc, phòng, loại slot (dòng 88–97).
  - **R10.** Track: bỏ `None`, sắp theo `position` (mặc định 0) (dòng 98–108).
  - **R11.** Tag: sắp theo tên không phân biệt hoa thường (dòng 109–112).
  - **R12.** Phòng: chỉ phòng trong tập đã chọn (dòng 113–117).
  - **R13.** Diễn giả: ảnh đại diện (3 kích cỡ) chỉ khi cấu hình cho phép và có ảnh (dòng 118–144).
- **Trường hợp biên:** slot có bài nhưng không có thời lượng và không có cả giờ bắt đầu lẫn kết thúc bị bỏ qua hoàn toàn (R7). Slot không có bài không chịu điều kiện này và luôn được đưa vào `talks` (R9).

---

### #5 `_deserialize_changes` — `domain/changes.py:63-163` (CC 28)

- **Mục đích:** Chuyển dữ liệu thay đổi đã lưu (JSON) thành đối tượng thật: bài, slot, phòng, và thời gian.
- **Đầu vào:** `serialized` (dict với `new_talks`, `canceled_talks`, `moved_talks`, `count`, `action`); `event`.
- **Đầu ra:** dict thay đổi với đối tượng thật.
- **Quy tắc nghiệp vụ:**
  - **R1.** Thu thập mã bài, id slot, id phòng cần tải từ dữ liệu (dòng 68–81).
  - **R2.** Tải bài theo mã trong sự kiện, nạp kèm diễn giả (dòng 83–90). Tải slot theo id, nạp kèm bài, phòng, lịch (dòng 92–99). Tải phòng theo id trong sự kiện (dòng 101–105).
  - **R3.** Slot mới và slot bị hủy: nếu tìm thấy slot, gắn bài nếu có (dòng 115–129).
  - **R4.** Slot đổi: bắt buộc có bài (dòng 139). Lấy phòng cũ và mới nếu có (dòng 140–145). Thêm mục gồm bài, thời gian cũ và mới (chuyển từ chuỗi), phòng cũ và mới, thông tin mới, slot mới (dòng 147–161).
  - **R5.** Slot đổi không có bài bị bỏ qua (dòng 139).
- **Trường hợp biên:** mã bài không tồn tại trong sự kiện thì slot mới và hủy không có bài. Slot đổi không có bài không được thêm.

---

### #14 `ScheduleData.data` (cached_property) — `interfaces/exporters.py:65-147` (CC 23)

- **Mục đích:** Gom slot của lịch theo ngày và theo phòng, dùng cho các định dạng xuất lịch.
- **Đầu ra:** các giá trị của dict theo ngày: `index`, `start`, `end`, `first_start`, `last_end`, `rooms` (danh sách phòng đã sắp xếp, mỗi phòng có danh sách slot).
- **Quy tắc nghiệp vụ:**
  - **R1.** Tập slot: tất cả nếu `with_accepted`, không thì chỉ slot hiển thị. Lọc thêm theo `talks_filter` (dòng 69–73).
  - **R2.** Nạp kèm bài, diễn giả, và tài nguyên/tag nếu cần. Bật đăng ký khán giả thì gắn trạng thái (dòng 74–90).
  - **R3.** Mỗi ngày trong khoảng sự kiện có một mục. Ngày bắt đầu lúc `DAY_START_HOUR`, ngày kết thúc là ngày sau đó lúc `DAY_START_HOUR - 1:59` (dòng 91–109).
  - **R4.** Bỏ qua slot không có giờ bắt đầu, không có phòng, hoặc không có bài khi không có giờ nghỉ (dòng 112–117).
  - **R5.** Slot bắt đầu trước 3 giờ sáng và không thuộc ngày đầu tiên được tính vào ngày trước (dòng 118–120).
  - **R6.** Slot thuộc ngày không có trong khoảng: bỏ qua (dòng 121–123).
  - **R7.** Gom slot theo tên phòng. Phòng mới có id, guid, tên, mô tả, vị trí (dòng 124–134).
  - **R8.** Giữ giờ bắt đầu sớm nhất và giờ kết thúc muộn nhất của ngày (dòng 135–138).
  - **R9.** Phòng trong mỗi ngày sắp theo vị trí, không có vị trí thì theo id (dòng 140–146).

---

### #28 `get_talk_warnings` — `domain/warnings.py:20-135` (CC 18)

- **Mục đích:** Trả danh sách cảnh báo của một slot: giới hạn sức chứa đăng ký, phòng không đủ giờ rảnh, trùng phòng, diễn giả không rảnh hoặc bị trùng lịch.
- **Đầu vào:** `schedule`, `talk`; `with_speakers=True`, `room_avails=None`, `room_overlap_ids=None`, `speaker_overlaps_by_talk=None`.
- **Đầu ra:** list các dict cảnh báo (có `type`, `message`, `url`, và `speaker` cho cảnh báo diễn giả).
- **Quy tắc nghiệp vụ:**
  - **R1.** Thiếu giờ bắt đầu, bài, hoặc phòng: trả `[]` (dòng 37–38).
  - **R2.** Thêm cảnh báo sức chứa đăng ký (dòng 40).
  - **R3.** Lịch dùng giờ rảnh của phòng: nếu phòng có giờ rảnh mà không có khoảng nào bao trùm slot, cảnh báo `room` (dòng 43–60).
  - **R4.** Trùng phòng: dùng tập đã tính sẵn nếu có, không thì truy vấn slot khác cùng phòng giao với thời gian của slot (dòng 61–73). Có trùng thì cảnh báo `room_overlap` (dòng 74–83).
  - **R5.** Với mỗi diễn giả, khi bật kiểm tra giờ rảnh: nếu diễn giả có giờ rảnh mà không khoảng nào bao trùm slot thì cảnh báo `speaker` không rảnh (dòng 85–104).
  - **R6.** Với mỗi diễn giả: trùng lịch với slot khác (dùng tập đã tính sẵn nếu có, không thì truy vấn) thì cảnh báo `speaker` trùng lịch (dòng 105–133).
- **Trường hợp biên:** diễn giả không có giờ rảnh nào không bị cảnh báo ở R5.

---

### #43 `FrabJsonExporter._get_data` — `interfaces/exporters.py:199-313` (CC 16)

- **Mục đích:** Dựng dữ liệu JSON theo định dạng Frab cho lịch: thông tin hội nghị, phòng, track, ngày, và các bài kèm diễn giả, liên kết, tệp đính kèm.
- **Đầu ra:** dict theo cấu trúc Frab.
- **Quy tắc nghiệp vụ:**
  - **R1.** Phần `conference` gồm mã sự kiện, tiêu đề, khoảng ngày, số ngày, khung giờ 5 phút, múi giờ, màu chính (dòng 205–213).
  - **R2.** Danh sách phòng xuất khẩu, gồm tên, slug, guid, mô tả (hoặc `None` nếu rỗng), sức chứa (dòng 214–223).
  - **R3.** Danh sách track của sự kiện (dòng 224–227).
  - **R4.** Mỗi ngày: chỉ số, ngày, thời điểm đầu và cuối theo múi giờ sự kiện (dòng 228–233).
  - **R5.** Với mỗi phòng trong ngày, mỗi slot có: guid, mã và id bài, logo (nếu có ảnh), thời gian, thời lượng, slug, URL, tiêu đề, track, loại bài, ngôn ngữ, tóm tắt, mô tả, cờ không ghi hình (dòng 236–264).
  - **R6.** Diễn giả trong slot: mã, tên, ảnh đại diện chỉ khi có ảnh và cấu hình cho phép, tiểu sử, guid, URL (dòng 265–283).
  - **R7.** Liên kết: tài nguyên có link (dòng 284–292). Tệp đính kèm: tài nguyên không có link (dòng 295–303).

---

### #48 `build_changelog` — `domain/changelog.py:11-62` (CC 15)

- **Mục đích:** Trả các lịch đã phát hành của sự kiện, đã nạp đầy đủ để hiển thị nhật ký thay đổi (feed Atom).
- **Đầu vào:** `event`; `limit=None`.
- **Đầu ra:** danh sách lịch.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có lịch đã phát hành: trả danh sách rỗng (dòng 15–17).
  - **R2.** Có `limit`: lấy `limit + 1` lịch đầu tiên, để có lịch trước của lịch cuối (dòng 18–19).
  - **R3.** Mỗi lịch có `previous_schedule` là lịch liền sau trong danh sách (dòng 21–24).
  - **R4.** Lấy slot của các lịch có phòng, thời gian bắt đầu, hiển thị, và bài (dòng 26–34).
  - **R5.** Phòng và bài được nạp riêng theo khóa, không nạp kèm, để tránh truy vấn lặp (dòng 36–50).
  - **R6.** Gắn phòng, bài, lịch vào từng slot, rồi gom slot theo lịch vào `scheduled_talks` (dòng 53–60).
  - **R7.** Trả đúng `limit` lịch, hoặc tất cả (dòng 62).

---

### #56 `calculate_schedule_changes` — `domain/changes.py:166-243` (CC 14)

- **Mục đích:** So sánh lịch hiện tại với lịch đã phát hành trước đó, và tìm bài mới, bài bị hủy, bài đổi.
- **Đầu vào:** `schedule`.
- **Đầu ra:** dict `count`, `action`, `new_talks`, `canceled_talks`, `moved_talks`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có lịch trước: hành động `create`, không có thay đổi (dòng 175–177).
  - **R2.** Khóa một slot là bộ (bài, phòng, giờ bắt đầu địa phương). Lập ánh xạ khóa → slot cho cả hai lịch (dòng 184–191).
  - **R3.** Nhóm slot mới và cũ theo bài (dòng 193–204).
  - **R4.** Slot chỉ có ở lịch cũ (đổi hoặc bị xóa): với bài không còn trong lịch mới, các slot đó thành bị hủy. Với bài còn, xử lý theo `_handle_submission_move` (dòng 206–221).
  - **R5.** Slot chỉ có ở lịch mới (đổi hoặc mới): với bài chưa có trong lịch cũ, các slot đó thành bài mới. Với bài đã có, xử lý theo `_handle_submission_move` (dòng 223–235).
  - **R6.** Mỗi bài chỉ xử lý một lần (dòng 210, 224).
  - **R7.** `count` là tổng số bài mới, bị hủy, và đổi (dòng 237–241).

---

### #57 `_handle_submission_move` — `domain/changes.py:246-286` (CC 14)

- **Mục đích:** Với một bài, ghép các slot cũ và mới để phân loại thành đổi giờ/phòng, thêm mới, hoặc hủy.
- **Đầu vào:** `submission`, `old_slots`, `new_slots` (dict).
- **Đầu ra:** `(new, canceled, moved)`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy các slot cũ và mới của bài (dòng 250–255).
  - **R2.** Loại các slot có cùng (phòng, giờ bắt đầu) ở cả hai bên, vì chúng không đổi (dòng 256–263).
  - **R3.** Chênh lệch số slot còn lại: nếu cũ nhiều hơn, các slot cũ dư thành bị hủy. Nếu mới nhiều hơn, các slot mới dư thành slot mới (dòng 264–272).
  - **R4.** Ghép các cặp slot cũ và mới còn lại theo thứ tự thành đổi, kèm phòng và giờ cũ và mới (dòng 274–285).
- **Trường hợp biên:** `zip(..., strict=True)` ở R4 chỉ được gọi khi hai danh sách có cùng độ dài sau R3.

---

### #81 `_serialize_changes` — `domain/changes.py:16-60` (CC 12)

- **Mục đích:** Chuyển dict thay đổi thành dạng JSON lưu được: bài và slot đổi thành mã và id, thời gian đổi thành chuỗi ISO, phòng đổi thành pk.
- **Đầu ra:** dict đã serialize.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi bài mới và bài hủy: `id` và mã bài (hoặc `None`) (dòng 25–39).
  - **R2.** Với mỗi slot đổi: mã bài, giờ cũ và mới dạng ISO hoặc `None`, phòng cũ và mới theo pk hoặc `None`, thông tin mới, id slot mới hoặc `None` (dòng 41–58).

---

### #82 `_overlapping_pks` — `domain/warnings.py:239-261` (CC 12)

- **Mục đích:** Sinh các pk của slot bị trùng thời gian.
- **Đầu vào:** `entries`: danh sách `(pk, bắt_đầu, kết_thúc)`; `subset_pks`: tập pk cần kiểm tra, hoặc `None`.
- **Đầu ra:** generator các pk.
- **Quy tắc nghiệp vụ:**
  - **R1.** `subset_pks is None`: so sánh mọi cặp. Cặp trùng thì sinh cả hai pk (dòng 246–252). Hai khoảng trùng khi bắt đầu của mỗi bên nhỏ hơn kết thúc của bên kia (dòng 249).
  - **R2.** Có tập con: với mỗi pk trong tập, sinh pk đó một lần nếu nó trùng với bất kỳ slot nào khác (dòng 253–261).

---

### #100 `get_all_talk_warnings` — `domain/warnings.py:171-236` (CC 11)

- **Mục đích:** Tính cảnh báo cho tất cả slot của lịch trong một lần, dùng tập trùng lặp đã tính sẵn để giảm truy vấn.
- **Đầu vào:** `schedule`; `ids=None`, `filter_updated=None`.
- **Đầu ra:** dict `{slot: [cảnh báo]}` chỉ gồm slot có cảnh báo.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy slot có bài, có giờ bắt đầu, có phòng (dòng 173–187). Bật đăng ký thì gắn trạng thái (dòng 188–189). Lọc theo `filter_updated` (dòng 190–191).
  - **R2.** Giờ rảnh của các phòng hiển thị được nạp một lần (dòng 193–201).
  - **R3.** Có slot: khi quét đầy đủ (không có `filter_updated`), thêm các slot nghỉ vào tập quét. Khi quét một phần, thêm các slot không thuộc tập đang xét (dòng 204–221).
  - **R4.** Không có slot: tập trùng rỗng (dòng 222–223).
  - **R5.** Với mỗi slot, tính cảnh báo bằng `get_talk_warnings` kèm giờ rảnh phòng và tập trùng đã tính sẵn. Chỉ giữ slot có cảnh báo (dòng 224–235).

---

### #145 `_signup_capacity_warnings` — `domain/warnings.py:138-168` (CC 8)

- **Mục đích:** Cảnh báo khi phòng nhỏ hơn sức chứa đăng ký của bài.
- **Đầu ra:** list cảnh báo (có thể rỗng).
- **Quy tắc nghiệp vụ:**
  - **R1.** Trả `[]` khi tính năng đăng ký tắt, slot không có phòng, hoặc phòng không có sức chứa (dòng 139–144).
  - **R2.** Lấy trạng thái bài yêu cầu đăng ký từ annotate, nếu không có thì tính từ bài (dòng 145–147). Không yêu cầu đăng ký: `[]` (dòng 148–149).
  - **R3.** Sức chứa đăng ký của bài là `None`, hoặc sức chứa phòng không nhỏ hơn: `[]` (dòng 150–152).
  - **R4.** Còn lại: cảnh báo `signup_room_too_small`, nêu tên phòng, sức chứa phòng, và sức chứa đăng ký (dòng 153–166).

---

### #174 `merged_speaker_availabilities` — `domain/availability.py:24-53` (CC 7)

- **Mục đích:** Với mỗi slot có bài, tính giờ rảnh chung của các diễn giả.
- **Đầu ra:** dict `{id_slot: [Availability]}`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nạp giờ rảnh hợp lệ của mọi người trong sự kiện, gom theo người (dòng 31–33).
  - **R2.** Với mỗi slot có bài: lấy giờ rảnh của từng diễn giả có giờ rảnh (dòng 42–46).
  - **R3.** Một diễn giả có giờ rảnh: hợp của chúng (dòng 47–48).
  - **R4.** Nhiều diễn giả có giờ rảnh: giao của chúng (dòng 49–50).
  - **R5.** Không ai có giờ rảnh: danh sách rỗng (dòng 51–52).

---

### #175 `build_slot_vevent` — `domain/ical.py:25-51` (CC 7)

- **Mục đích:** Thêm một VEVENT iCalendar cho slot.
- **Đầu vào:** `slot`, `calendar`; `creation_time=None`, `netloc=None`.
- **Tác dụng phụ:** thêm component vào `calendar`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Slot thiếu giờ bắt đầu, giờ kết thúc địa phương, phòng, hoặc bài: không làm gì (dòng 27–28).
  - **R2.** Thời điểm tạo mặc định là bây giờ theo UTC. `netloc` mặc định lấy từ sự kiện (dòng 31–32).
  - **R3.** Thêm các trường: tóm tắt (tiêu đề và tên diễn giả), dtstamp, địa điểm (tên phòng), uid (mã sự kiện, mã bài, hậu tố slot và netloc), giờ bắt đầu và kết thúc địa phương, mô tả (tóm tắt bài), URL công khai (dòng 34–50).
  - **R4.** Các chuỗi đã loại ký tự điều khiển (dòng 37–39, 42, 49).

---

### #176 `TalkSlot.clean` — `models/slot.py:138-154` (CC 7)

- **Mục đích:** Kiểm tra slot khi lưu từ admin: giờ nằm trong sự kiện, thứ tự giờ, và phòng không bị ẩn.
- **Ngoại lệ:** `ValidationError` với dict lỗi theo trường (`start`, `end`, `room`).
- **Quy tắc nghiệp vụ:**
  - **R1.** Với `start` và `end`: kiểm tra nằm trong sự kiện. Lỗi được ghi theo tên trường (dòng 142–146).
  - **R2.** Kiểm tra `start <= end`. Lỗi được nối vào lỗi của `end` (dòng 147–150).
  - **R3.** Phòng bị ẩn: lỗi `ROOM_HIDDEN_ERROR` ở trường `room` (dòng 151–152).
  - **R4.** Có lỗi thì ném `ValidationError` (dòng 153–154).

---

### #253 `Availability.union` (classmethod) — `models/availability.py:144-161` (CC 4)

- **Mục đích:** Hợp các khoảng rảnh thành danh sách nhỏ nhất không chồng nhau.
- **Đầu vào:** danh sách `Availability`.
- **Đầu ra:** danh sách `Availability`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Danh sách rỗng: `[]` (dòng 148–149).
  - **R2.** Sắp theo thời điểm bắt đầu. Với mỗi khoảng tiếp theo: nếu chồng với khoảng cuối đã có thì gộp, không thì thêm mới (dòng 151–159).

---

### #302 `get_full_notifications` — `domain/notifications.py:37-48` (CC 3)

- **Mục đích:** Thông báo cho một diễn giả khi xem như lịch hiện tại là lần đầu: mọi slot đều là "tạo mới".
- **Đầu ra:** dict `{"create": ..., "update": []}`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có lịch hiện tại, hoặc không có diễn giả: danh sách `create` rỗng (dòng 41–42).
  - **R2.** Còn lại: các slot của lịch hiện tại có diễn giả đó trong `create` (dòng 43–47).

---

### #303 `TalkSlot.signup_status` (cached_property) — `models/slot.py:201-206` (CC 3)

- **Mục đích:** Trạng thái đăng ký của slot.
- **Đầu ra:** chuỗi hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có giá trị đã annotate: dùng giá trị đó (dòng 202–203).
  - **R2.** Không có bài: `None` (dòng 204–205).
  - **R3.** Còn lại: trạng thái đăng ký của bài (dòng 206).

---

### #386 `active_schedule_pks` — `domain/room.py:35-39` (CC 2)

- **Mục đích:** Danh sách pk của các lịch đang hoạt động: lịch WIP và lịch đã phát hành hiện tại.
- **Đầu ra:** danh sách pk.
- **Quy tắc nghiệp vụ:**
  - **R1.** Luôn có pk lịch WIP (dòng 36).
  - **R2.** Thêm pk lịch hiện tại nếu có (dòng 37–38).

---

### #387 `Schedule.previous_schedule` (cached_property) — `models/schedule.py:114-118` (CC 2)

- **Mục đích:** Lịch phát hành ngay trước lịch này.
- **Đầu ra:** `Schedule` hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy các lịch khác của sự kiện (dòng 115).
  - **R2.** Nếu lịch này đã phát hành: lấy lịch có thời điểm phát hành sớm hơn (dòng 116–117).
  - **R3.** Sắp theo thời điểm phát hành giảm dần, lấy lịch đầu tiên (dòng 118).

---

### #388 `TalkSlot.event` (cached_property) — `models/slot.py:157-158` (CC 2)

- **Mục đích:** Sự kiện của slot.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có bài: sự kiện của bài. Không có: sự kiện của lịch (dòng 158).

---

### #389 `TalkSlot.frab_slug` (cached_property) — `models/slot.py:233-241` (CC 2)

- **Mục đích:** Slug Frab của slot, dùng trong URL xuất.
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Thay khoảng trắng bằng `-`, đổi thành chữ thường, bỏ dấu và ký tự không phải ASCII, bỏ ký tự không hợp lệ theo regex, bỏ `-` đầu cuối (dòng 234–238).
  - **R2.** Tiêu đề rỗng sau khi làm sạch: `<slug_sự_kiện>-<pk_bài><hậu_tố>` (dòng 239–241).
  - **R3.** Còn lại: `<slug_sự_kiện>-<pk_bài><hậu_tố>-<tiêu_đề>` (dòng 240).

## Đợt 12 — `mail/` và `person/` (16 unit trong mẫu 400)

Nguồn mã: `src/pretalx/mail/` và `src/pretalx/person/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Bản này đã sửa theo kết quả đối chiếu với mã nguồn.

---

### #1 `SpeakerProfileForm.__init__` — `person/interfaces/forms/profile.py:31-150` (CC 38)

- **Mục đích:** Dựng form hồ sơ diễn giả: tên, email, ngôn ngữ, ảnh đại diện, tiểu sử (kèm gợi ý từ hồ sơ khác), và các trường nội bộ, tùy theo vai trò và cấu hình.
- **Đầu vào:** `event` (bắt buộc từ khóa); `name=None`, `with_email=True`, `essential_only=False`, `is_orga=False`; `instance` (trong kwargs).
- **Tác dụng phụ:** đặt `self.event`, `self.user`, `_show_email`, `_show_locale`; thay đổi `self.fields`, `self.initial`, `self.data` trong một số trường hợp.
- **Quy tắc nghiệp vụ:**
  - **R1.** `_show_email` đúng khi có `with_email`, có `instance`, và không ở chế độ chỉ thiết yếu (dòng 46).
  - **R2.** `_show_locale` đúng khi là ban tổ chức, không chỉ thiết yếu, có `instance`, và sự kiện có hơn một ngôn ngữ đặt tên (dòng 47–52).
  - **R3.** Sau khi gọi lớp cha: nếu có trường `availabilities`, gắn sự kiện, `instance` và giá trị khởi tạo (dòng 56–60).
  - **R4.** Tên khởi tạo: tên của `instance` nếu có, không thì `name` truyền vào, không thì tên người dùng (dòng 62–65). Trường tên được tạo lại từ `User` với giá trị khởi tạo và trạng thái chỉ đọc (dòng 66–72). Gọi `_update_cfp_texts("name")` (dòng 72).
  - **R5.** Email: nếu `_show_email`, có email tài khoản thì đặt placeholder là email đó, và đặt help text nếu chưa có. Không `_show_email`: xóa trường email (dòng 74–84).
  - **R6.** Ngôn ngữ: nếu `_show_locale`, đặt lựa chọn đầu tiên là "Tự động" kèm ngôn ngữ dự phòng (ngôn ngữ người dùng, nếu không hợp lệ thì ngôn ngữ sự kiện) (dòng 86–100). Không thì xóa trường (dòng 101–102).
  - **R7.** Ảnh đại diện (nếu có trường): truyền người dùng, ảnh hiện tại (chỉ khi `instance` đã lưu), chế độ chỉ tải lên theo `is_orga`, và dựng dữ liệu widget (dòng 104–113).
  - **R8.** Thứ tự và nhãn: nếu có cấu hình trường, sắp lại theo cấu hình (dòng 115–119). Không có cấu hình: đặt nhãn của từng trường theo `cfp_field_label` nếu có (dòng 120–123).
  - **R9.** Tiểu sử: nếu có trường `biography`, có người dùng, không phải ban tổ chức, không chỉ đọc, và tiểu sử hiện tại trống, lấy các tiểu sử có nội dung từ hồ sơ khác làm gợi ý. Nếu có gợi ý thì thay widget bằng `BiographyWidget` (dòng 125–143).
  - **R10.** Không phải ban tổ chức: xóa trường `internal_notes` (dòng 145–146).
  - **R11.** Form đã gắn dữ liệu, không hợp lệ, và có lỗi ở `availabilities`: thay dữ liệu `availabilities` bằng giá trị khởi tạo để tránh hiển thị lỗi lặp lại (dòng 148–150).

---

### #12 `bulk_create_drafts` — `mail/domain/queue.py:62-151` (CC 24)

- **Mục đích:** Render hàng loạt một mẫu thư cho danh sách người nhận, gộp các thư trùng (cùng diễn giả, tiêu đề, nội dung), và lưu các thư duy nhất dưới dạng nháp.
- **Đầu vào:** `template`; `recipients` (danh sách dict); `progress=None` (hàm nhận `(i, tổng)`).
- **Đầu ra:** `(saved_mails, render_failures)`.
- **Tác dụng phụ:** tạo bản ghi `QueuedMail` ở trạng thái nháp trong một transaction.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nạp trước các diễn giả theo `speaker_id` (dòng 71–77) và theo `user_id` cho các mục không có `speaker_id` (dòng 78–84), các bài theo `submission_id` (dòng 86–92), và các slot theo `slot_id` (dòng 94–107), đều thuộc sự kiện.
  - **R2.** Với mỗi người nhận, gọi `progress` nếu có (dòng 114–115). Tìm diễn giả theo `speaker_id` hoặc `user_id`. Không tìm thấy thì bỏ qua (dòng 116–121).
  - **R3.** Ngữ cảnh gồm người dùng là `Recipient(speaker)`, và bài hoặc slot nếu có id (dòng 123–127).
  - **R4.** Ngôn ngữ là ngôn ngữ hiệu lực của diễn giả, rồi được thay bằng ngôn ngữ email của bài nếu có bài (dòng 129–131).
  - **R5.** Render mẫu thành thư. Lỗi `SendMailException` làm tăng số lỗi và bỏ qua người nhận (dòng 133–139).
  - **R6.** Gộp theo khóa `(diễn giả, tiêu đề, nội dung)`. Mỗi nhóm giữ thư đầu tiên và danh sách bài liên quan (dòng 141–144).
  - **R7.** Trong một transaction, lưu từng nhóm bằng `save_draft` với diễn giả và bài. Chỉ thư được lưu mới vào danh sách kết quả (dòng 146–150).
- **Trường hợp biên:** người nhận không có bài thì danh sách bài của nhóm rỗng. Hai người nhận cùng diễn giả, tiêu đề và nội dung sẽ được gộp thành một thư.

---

### #13 `WriteSessionMailForm.clean` — `mail/interfaces/forms/compose.py:169-248` (CC 24)

- **Mục đích:** Xác định danh sách người nhận của thư gửi theo bài, từ bộ lọc, bài chọn cụ thể, và diễn giả chọn cụ thể; đồng thời tính các cảnh báo về người nhận không có email.
- **Đầu ra:** `cleaned_data`. Đặt `_recipients`, `unreachable_recipients`, `submissionless_placeholder_recipients`, `account_link_placeholders`, `account_link_recipients`.
- **Ngoại lệ:** `ValidationError` khi không có bộ lọc, bài hay diễn giả nào được chọn (dòng 174–179).
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có bộ lọc, không có bài và không có diễn giả chọn: lỗi "Please select at least one filter or specific proposals/speakers as recipients." (dòng 174–179).
  - **R2.** Có bộ lọc: lấy các bài đã lọc, nạp kèm track, loại bài, diễn giả đã sắp xếp. Không có: rỗng (dòng 181–186).
  - **R3.** Có bài chọn cụ thể: hợp với tập trên (dòng 188–194).
  - **R4.** Có lịch hiện tại: nạp kèm các slot hiển thị của lịch (dòng 196–206).
  - **R5.** Mỗi bài: nếu có slot hiện tại, mỗi slot × mỗi diễn giả là một người nhận có kèm slot. Không có slot: mỗi diễn giả một người nhận không kèm slot (dòng 208–222).
  - **R6.** Có diễn giả chọn cụ thể: thêm mỗi diễn giả một người nhận (dòng 223–224).
  - **R7.** Lọc theo `managed_recipients`: `exclude` giữ diễn giả có tài khoản, `only` giữ diễn giả không có tài khoản (dòng 226–231).
  - **R8.** Với mỗi diễn giả chưa gặp: nếu không có email hiệu lực, thêm vào danh sách không liên lạc được (dòng 234–240).
  - **R9.** Tính các placeholder không có bài và placeholder liên kết tài khoản, rồi trả `cleaned_data` (dòng 242–248).
- **Trường hợp biên:** cùng một diễn giả có thể xuất hiện nhiều lần (một lần cho mỗi slot). Danh sách không liên lạc được chỉ chứa mỗi diễn giả một lần.

---

### #18 `get_mail_context` — `mail/domain/context.py:85-121` (CC 20)

- **Mục đích:** Xác định các placeholder thư đủ điều kiện từ các giá trị có sẵn, rồi trả về `MailContext`.
- **Đầu vào:** `safe_extra_context=None`; `**kwargs` (giá trị có thể là `None`).
- **Đầu ra:** `MailContext`.
- **Ngoại lệ:** lỗi từ `_validate_safe_extra_context` khi giá trị không an toàn (dòng 90).
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra `safe_extra_context` (dòng 90).
  - **R2.** Chuyển các `UrlString` trong `safe_extra_context` thành chuỗi an toàn đã đánh dấu. Các giá trị khác giữ nguyên (dòng 91–99).
  - **R3.** Bỏ các tham số có giá trị `None` (dòng 100).
  - **R4.** Nếu có bài nhưng không có slot, và slot của bài có giờ bắt đầu và phòng, dùng slot đó làm ngữ cảnh `slot` (dòng 102–105).
  - **R5.** Có `user` và người dùng đó không có tài khoản liên kết: đánh dấu làm giảm liên kết tài khoản (dòng 106).
  - **R6.** Với mỗi placeholder đăng ký: nếu đủ mọi ngữ cảnh bắt buộc, và placeholder yêu cầu tài khoản và đang làm giảm liên kết, đặt giá trị rỗng. Ngược lại đăng ký placeholder (dòng 109–118).
  - **R7.** Thêm `safe_extra_context` vào giá trị (dòng 119–120).
  - **R8.** Trả `MailContext` với ngữ cảnh, placeholder đã đăng ký, và giá trị (dòng 121).

---

### #19 `merge_speaker_profiles` — `person/domain/profile.py:172-244` (CC 20)

- **Mục đích:** Gộp hồ sơ diễn giả `merged` vào `survivor` theo lựa chọn của ban tổ chức, rồi xóa hồ sơ bị gộp.
- **Đầu vào:** `merged`, `survivor`; bắt buộc từ khóa `choices` (dict); `user=None`.
- **Đầu ra:** `survivor`.
- **Tác dụng phụ:** sửa và lưu hai hồ sơ, chuyển câu trả lời, vai trò, phản hồi và thư; xóa `merged`; ghi nhật ký `pretalx.speaker.merge`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi trường trong `MERGE_PROFILE_FIELDS` có lựa chọn `merged`: gán giá trị của `merged` cho `survivor` (dòng 175–177).
  - **R2.** Ghi chú nội bộ: nếu `merged` có ghi chú, nối vào ghi chú của `survivor` bằng hai dòng trống, hoặc sao chép nếu `survivor` không có (dòng 179–186). Ghi nhật ký `internal_notes_merged`.
  - **R3.** Nếu `merged` đã đến và `survivor` chưa, đặt `survivor` đã đến (dòng 187–189).
  - **R4.** Ảnh đại diện: nếu lựa chọn là `merged` và `merged` có ảnh, đổi ảnh giữa hai hồ sơ, rồi gán ảnh cho người dùng của `survivor` (dòng 191–197). Ảnh bị bỏ được lưu lại để dọn dẹp file (dòng 198–200).
  - **R5.** Lịch rảnh: nếu lựa chọn là `merged`, xóa lịch rảnh của `survivor` và chuyển lịch của `merged` sang. Không thì xóa lịch của `merged` (dòng 202–206).
  - **R6.** Câu trả lời: với mỗi câu trả lời của `merged`, nếu lựa chọn là `merged`, hoặc không có lựa chọn và `survivor` chưa có câu trả lời cho câu hỏi đó, xóa câu trả lời cũ của `survivor` rồi chuyển câu trả lời sang. Ngược lại xóa câu trả lời đó (dòng 208–221).
  - **R7.** Vai trò diễn giả: vai trò của `merged` trên bài mà `survivor` đã có thì xóa, không thì chuyển sang `survivor` (dòng 223–233).
  - **R8.** Chuyển phản hồi và thư đã gửi sang `survivor` (dòng 235–239).
  - **R9.** Xóa `merged`, lưu `survivor`, ghi nhật ký (dòng 241–243).

---

### #37 `SpeakerMergeForm.__init__` — `person/interfaces/forms/profile.py:250-316` (CC 17)

- **Mục đích:** Tạo danh sách các mục so sánh giữa hai hồ sơ để ban tổ chức chọn giá trị khi gộp.
- **Đầu vào:** `merged`, `survivor` (bắt buộc từ khóa); các tham số của lớp cha.
- **Tác dụng phụ:** đặt `self.items` (danh sách mục so sánh); đặt `self.merged`, `self.survivor`, `self.event`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi trường trong `MERGE_PROFILE_FIELDS`: giá trị rỗng thành `""`. Ngôn ngữ đổi thành tên hiển thị (dòng 257–262). Thêm mục với nhãn từ `cfp_field_label` hoặc tên ngắn của trường, kiểu `markdown` cho tiểu sử và `text` cho các trường khác (dòng 263–273).
  - **R2.** Thêm mục ảnh đại diện nếu một trong hai hồ sơ có ảnh (dòng 274–281).
  - **R3.** Thêm mục lịch rảnh nếu một trong hai hồ sơ có lịch (dòng 282–291).
  - **R4.** Lấy các câu hỏi hiệu lực dành cho diễn giả. Với mỗi câu hỏi có câu trả lời ở một trong hai hồ sơ, thêm mục với khóa `question_<pk>` (dòng 292–315).
- **Trường hợp biên:** câu hỏi không có câu trả lời ở cả hai hồ sơ bị bỏ qua (dòng 308–309).

---

### #77 `save_draft` — `mail/domain/queue.py:25-59` (CC 12)

- **Mục đích:** Lưu một thư đã render thành bản ghi nháp trong hộp thư đi.
- **Đầu vào:** `mail`; `to=None`, `to_speakers=None`, `submissions=None`, `attachments=None`.
- **Đầu ra:** `mail` đã lưu, hoặc `None` khi không có người nhận.
- **Tác dụng phụ:** ghi nhật ký `pretalx.mail.skipped` cho diễn giả không có email; tạo bản ghi thư.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi diễn giả không có email hiệu lực: ghi nhật ký `pretalx.mail.skipped` và cảnh báo (dòng 31–42). Chỉ giữ diễn giả có email hiệu lực (dòng 43).
  - **R2.** `to` không `None` thì gán cho thư (dòng 44–45).
  - **R3.** Không có `to` và không có diễn giả sau khi lọc: trả `None`, không lưu (dòng 46–47).
  - **R4.** `attachments` không `None` thì gán cho thư (dòng 48–49).
  - **R5.** Lưu thư với `force_insert=True` (dòng 54). Thêm diễn giả và bài vào quan hệ bằng `add` (dòng 55–58).
  - **R6.** Trả thư (dòng 59).

---

### #78 `resolve_envelope` — `mail/domain/smtp.py:102-127` (CC 12)

- **Mục đích:** Xác định người gửi, địa chỉ trả lời, và backend gửi cho một thư đi.
- **Đầu vào:** `event` (có thể `None` với thư hệ thống); `reply_to` (danh sách, chuỗi phân cách bằng dấu phẩy, hoặc rỗng).
- **Đầu ra:** `(sender, reply_to, backend)`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chuẩn hóa `reply_to` thành danh sách, bỏ địa chỉ rỗng (dòng 109–110).
  - **R2.** `event` là `None`: người gửi là `MAIL_FROM` với tên "pretalx", backend mặc định (dòng 112–113).
  - **R3.** Có `event`: backend lấy theo cấu hình sự kiện (dòng 115). Người gửi là `MAIL_FROM`, và thay bằng `mail_from` của sự kiện nếu bật SMTP riêng và có giá trị (dòng 116–118).
  - **R4.** `reply_to` rỗng: lấy `reply_to` của sự kiện. Vẫn rỗng và người gửi là `MAIL_FROM`: dùng email của sự kiện (dòng 120–122).
  - **R5.** `reply_to` là chuỗi: chuyển thành danh sách với tên sự kiện (dòng 123–124).
  - **R6.** Người gửi cuối cùng là `formataddr` với tên sự kiện và địa chỉ đã tách (dòng 126).

---

### #79 `MailSettingsForm.clean` — `mail/interfaces/forms/config.py:92-146` (CC 12)

- **Mục đích:** Kiểm tra cấu hình SMTP riêng của sự kiện.
- **Đầu ra:** Django dùng `self.cleaned_data` của form sau khi `clean` chạy xong. Hàm chỉ có một lệnh `return data` (dòng 102), trong nhánh không dùng SMTP riêng. Khi dùng SMTP riêng, hàm không có `return` và trả `None`. Lỗi được thêm vào từng trường bằng `add_error`: lỗi được ghi vào `form.errors` và trường tương ứng bị xóa khỏi `self.cleaned_data`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Mật khẩu là placeholder, hoặc không có mật khẩu nhưng có tên người dùng: dùng mật khẩu đã lưu (dòng 94–98).
  - **R2.** Không dùng SMTP riêng: trả `data` ngay, không kiểm tra thêm (dòng 100–102).
  - **R3.** Thiếu `smtp_host`: lỗi bắt buộc ở `smtp_host` (dòng 104–110).
  - **R4.** Thiếu `mail_from`: lỗi "You have to provide a sender address if you use a custom SMTP server." (dòng 111–119).
  - **R5.** Bật cả TLS và SSL: lỗi ở `smtp_use_tls` (dòng 120–128).
  - **R6.** Không bật mã hóa và máy chủ không thuộc danh sách localhost: lỗi bắt buộc chọn SSL hoặc STARTTLS ở `smtp_host` (dòng 129–146).
- **Trường hợp biên:** `smtp_host` trống và không mã hóa: `smtp_host` nhận hai lỗi, một từ R3 và một từ R6. Vì giá trị rỗng không nằm trong danh sách localhost.

---

### #80 `User.get_permissions_for_event` — `person/models/user.py:334-371` (CC 12)

- **Mục đích:** Trả tập quyền của người dùng trong một sự kiện, và lưu vào bộ nhớ đệm.
- **Đầu vào:** `event`.
- **Đầu ra:** `set` các quyền.
- **Tác dụng phụ:** đặt `event_permission_cache[event.pk]` gồm `permissions` và `reviewer_team_pks`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có bộ nhớ đệm có khóa `permissions`: trả về ngay (dòng 336–338).
  - **R2.** Quản trị viên: có một tập quyền cố định gồm tạo sự kiện, đổi nhóm, đổi thiết lập tổ chức, đổi thiết lập sự kiện, đổi bài. Không có quyền review (dòng 340–349).
  - **R3.** Lấy các nhóm của người dùng thuộc cùng tổ chức, và hoặc áp dụng cho mọi sự kiện, hoặc chứa sự kiện này (dòng 350–355).
  - **R4.** Với mỗi nhóm: cộng quyền của nhóm (dòng 358). Nếu nhóm không phải reviewer hoặc đã có sentinel `__all__`: bỏ qua (dòng 359–360).
  - **R5.** Nhóm reviewer không giới hạn track: đặt sentinel `__all__` (dòng 361–364). Ngược lại thêm pk nhóm (dòng 365–366).
  - **R6.** Lưu bộ nhớ đệm và trả quyền (dòng 367–371).

---

### #95 `_scan_markdown_state` — `mail/domain/preview.py:27-41` (CC 11)

- **Mục đích:** Máy trạng thái đơn giản duyệt Markdown từng ký tự, để biết vị trí cuối có đang trong khối mã hoặc trong đích liên kết hay không.
- **Đầu vào:** `text`, `state`.
- **Đầu ra:** trạng thái cuối (một trong `_STATE_TEXT`, `_STATE_CODE`, `_STATE_LINK_TARGET`).
- **Quy tắc nghiệp vụ:**
  - **R1.** Ký tự xuống dòng đặt trạng thái về văn bản thường, bất kể trạng thái trước (dòng 29–30).
  - **R2.** Đang trong khối mã: dấu backtick đóng khối (dòng 31–33).
  - **R3.** Đang trong đích liên kết: dấu `)` đóng đích (dòng 34–36).
  - **R4.** Dấu backtick khi không ở trạng thái trên: mở khối mã (dòng 37–38).
  - **R5.** Dấu `(` ngay sau `]`: mở đích liên kết (dòng 39–40).

---

### #96 `send_draft` — `mail/domain/send.py:53-108` (CC 11)

- **Mục đích:** Chuyển một thư nháp đã lưu sang trạng thái đang gửi, và giao cho worker gửi.
- **Đầu vào:** `mail`; bắt buộc từ khóa `requestor=None`, `orga=True`.
- **Ngoại lệ:** `RuntimeError` khi thư chưa lưu (dòng 58–59). `ValidationError` khi thư đã gửi hoặc đang gửi (dòng 61–64).
- **Tác dụng phụ:** đổi trạng thái thư thành `SENDING`; gửi tín hiệu trước và sau khi gửi; ghi nhật ký `pretalx.mail.sent`; gọi tác vụ nền.
- **Quy tắc nghiệp vụ:**
  - **R1.** Thư chưa lưu: lỗi `RuntimeError` (dòng 58–59).
  - **R2.** Thư ở trạng thái `SENT` hoặc `SENDING`: lỗi `ValidationError` (dòng 61–64).
  - **R3.** Trong một transaction, gửi tín hiệu trước gửi khi có sự kiện (dòng 69–70).
  - **R4.** Nếu thư đã có thời điểm gửi, hoặc đang ở `SENT` hoặc `SENDING`: nếu có thời điểm gửi mà trạng thái không phải `SENT` thì đặt `SENT` và lưu. Sau đó kết thúc (dòng 72–80).
  - **R5.** Đặt `SENDING`, xóa lỗi cũ, và lưu (dòng 82–85).
  - **R6.** Ngoài transaction, gọi tác vụ nền. Nếu lỗi `OSError` hoặc `OperationalError`: đánh dấu thất bại và kết thúc (dòng 90–94).
  - **R7.** Ghi nhật ký `pretalx.mail.sent` với địa chỉ của người nhận (dòng 96–106).
  - **R8.** Có sự kiện: gửi tín hiệu sau gửi (dòng 107–108).

---

### #97 `MailDetailForm.save` — `mail/interfaces/forms/queued_mail.py:48-76` (CC 11)

- **Mục đích:** Lưu thư đã chỉnh sửa, xóa bản HTML đã cache khi nội dung đổi, và chuyển địa chỉ trùng với diễn giả thành liên kết người nhận.
- **Đầu vào:** `*args`, `**kwargs` (chuyển cho lớp cha).
- **Đầu ra:** đối tượng đã lưu.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nội dung văn bản đổi: xóa `text_html` đã cache (dòng 55–56).
  - **R2.** Lưu bằng lớp cha (dòng 57).
  - **R3.** Trường `to` đổi: tách địa chỉ, chuyển chữ thường, bỏ khoảng trắng và phần rỗng (dòng 58–65).
  - **R4.** Với mỗi địa chỉ, nếu khớp với diễn giả của sự kiện: thêm diễn giả vào người nhận, và ghi nhận địa chỉ đã khớp (dòng 66–71).
  - **R5.** Các địa chỉ không khớp còn lại được ghép lại thành `to` (dòng 72–74). Lưu lại (dòng 75).
  - **R6.** Trả đối tượng (dòng 76).

---

### #121 `filter_recipients` — `mail/domain/smtp.py:79-99` (CC 9)

- **Mục đích:** Chuẩn hóa danh sách địa chỉ người nhận và bỏ các địa chỉ thuộc tên miền thử nghiệm khi không ở chế độ gỡ lỗi.
- **Đầu vào:** `to` (chuỗi hoặc danh sách).
- **Đầu ra:** danh sách địa chỉ.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chuỗi thành danh sách một phần tử (dòng 86–87). Bỏ địa chỉ rỗng (dòng 88).
  - **R2.** Khi không ở chế độ gỡ lỗi và backend mặc định không phải locmem: bỏ địa chỉ kết thúc bằng một trong các tên miền gỡ lỗi (dòng 89–98).
  - **R3.** Còn lại: giữ nguyên danh sách (dòng 99).

---

### #142 `get_used_placeholders` — `mail/domain/placeholders.py:372-384` (CC 8)

- **Mục đích:** Liệt kê tên placeholder dạng `{tên}` được dùng trong văn bản.
- **Đầu vào:** `text` (chuỗi, đối tượng có `data`, dict đa ngôn ngữ, hoặc giá trị khác).
- **Đầu ra:** `set` tên placeholder.
- **Quy tắc nghiệp vụ:**
  - **R1.** Rỗng: tập rỗng (dòng 373–374).
  - **R2.** Chuỗi: lấy tên trường từ `string.Formatter().parse`, bỏ phần rỗng (dòng 375–376).
  - **R3.** Đối tượng có thuộc tính `data` truthy: đệ quy vào `data` (dòng 377–378).
  - **R4.** Dict: hợp kết quả đệ quy của mọi giá trị (dòng 379–383).
  - **R5.** Còn lại: tập rỗng (dòng 384).

---

### #173 `UserEventPreferences._retrieve_parent` — `person/models/preferences.py:46-71` (CC 7)

- **Mục đích:** Tìm dict cha của một đường dẫn có dấu chấm trong tùy chọn, và khóa cuối.
- **Đầu vào:** `path` (ví dụ `a.b.c`); `create=False`.
- **Đầu ra:** `(dict_cha, khóa_cuối)`, hoặc `(None, khóa_cuối)` khi không tìm thấy.
- **Ngoại lệ:** `TypeError` khi `create=True` và gặp một khóa trung gian là giá trị không phải dict (dòng 60–64).
- **Quy tắc nghiệp vụ:**
  - **R1.** Tách đường dẫn theo dấu chấm, bắt đầu từ `preferences` (dòng 53–54).
  - **R2.** Với mỗi khóa trung gian: nếu là dict thì đi vào (dòng 56–58).
  - **R3.** Nếu khóa tồn tại nhưng không phải dict: `create=True` thì ném `TypeError`, không thì trả `(None, khóa_cuối)` (dòng 59–65).
  - **R4.** Khóa không tồn tại: `create=True` thì tạo dict rỗng và đi vào; không thì trả `(None, khóa_cuối)` (dòng 66–69).
  - **R5.** Hết đường dẫn: trả `(dict_cuối, khóa_cuối)` (dòng 71).

## Đợt 13 — phần còn lại của `mail/` và `person/` (30 unit trong mẫu 400)

Nguồn mã: `src/pretalx/mail/` và `src/pretalx/person/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #189 `assert_rendered` — `mail/domain/render.py:24-42` (CC 6)

- **Mục đích:** Chốt kiểm tra lúc khởi tạo: tiêu đề và nội dung phải đã render (`FormattedString` hoặc `SafeString`).
- **Đầu vào:** `subject`, `text`, `text_html` (có thể `None`).
- **Ngoại lệ:** `TypeError` khi giá trị không đúng kiểu (dòng 37–41).
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra lần lượt `subject`, `text` (không cho `None`) và `text_html` (cho phép `None`) (dòng 30–34).
  - **R2.** `text_html` là `None`: bỏ qua (dòng 35–36).
  - **R3.** Giá trị không phải `FormattedString` hoặc `SafeString`: ném `TypeError` với tên trường và kiểu thực tế (dòng 37–41).
- **Ghi chú:** dấu đã đánh không còn sau khi lưu vào DB, nên đường gửi đã lưu (`send_draft`) không kiểm tra lại được.

---

### #191 `create_speaker_profile` — `person/domain/profile.py:21-41` (CC 6)

- **Mục đích:** Tạo hồ sơ diễn giả do ban tổ chức tạo (không có tài khoản). Việc gửi lời mời được xử lý riêng.
- **Đầu vào:** `event`; bắt buộc từ khóa `name`, `email`, `locale`, `log_user`, với `name`, `email`, `locale` có thể `None`.
- **Ngoại lệ:** `ValueError` khi không có cả email lẫn tên (dòng 25–26).
- **Tác dụng phụ:** tạo `SpeakerProfile` với nguồn `ORGA`; ghi nhật ký `pretalx.speaker.create`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có email và không có tên: ném `ValueError` (dòng 25–26).
  - **R2.** Chuỗi rỗng của tên, email, ngôn ngữ được lưu thành `None` (dòng 27–33).
  - **R3.** Lưu hồ sơ, rồi ghi nhật ký với email hiệu lực và tên hiển thị (dòng 34–40).
  - **R4.** Trả hồ sơ (dòng 41).

---

### #192 `shred_user` — `person/domain/user.py:105-131` (CC 6)

- **Mục đích:** Xóa hẳn một tài khoản và dữ liệu liên quan. Từ chối nếu tài khoản còn bài, câu trả lời, hoặc nhóm; khi đó phải dùng `deactivate_user`.
- **Đầu vào:** `user`.
- **Ngoại lệ:** `UserDeletionError` khi tài khoản còn bài, câu trả lời, hoặc nhóm (dòng 119–121).
- **Tác dụng phụ:** xóa nhật ký, bỏ liên kết nhật ký của người dùng, xóa file, xóa câu trả lời review, xóa phản hồi; gửi tín hiệu xóa; xóa tài khoản.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trong `scopes_disabled()`, kiểm tra các điều kiện chặn: có bài mà người dùng là diễn giả (kể cả bài đã ẩn), có nhóm, có câu trả lời của người dùng là diễn giả, hoặc có câu trả lời thuộc bài của người dùng (dòng 110–118). Có điều kiện nào đúng thì ném `UserDeletionError`.
  - **R2.** Xóa toàn bộ nhật ký của người dùng (dòng 122).
  - **R3.** Các hành động do người dùng thực hiện: bỏ liên kết người thực hiện, giữ lại bản ghi (dòng 123).
  - **R4.** Xóa file của người dùng (dòng 124).
  - **R5.** Với mỗi câu trả lời là review của người dùng: xóa từng cái, để file câu trả lời cũng được xóa (dòng 125–128).
  - **R6.** Xóa phản hồi của người dùng với vai trò diễn giả (dòng 129).
  - **R7.** Gửi tín hiệu `delete_user_signal` với `db_delete=True`, rồi xóa tài khoản (dòng 130–131).

---

### #193 `get_client_ip` — `person/interfaces/forms/auth.py:41-58` (CC 6)

- **Mục đích:** Lấy địa chỉ IP của client để giới hạn tần suất đăng nhập và đăng ký, có tính đến proxy tin cậy.
- **Đầu ra:** chuỗi IP, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `TRUSTED_PROXY_COUNT` là `count`. Với `count > 0` và có header `X-Forwarded-For`: tách các mục bằng dấu phẩy, bỏ mục rỗng (dòng 49–55).
  - **R2.** Có ít nhất `count` mục: trả mục thứ `count` tính từ phải (dòng 56–57).
  - **R3.** Còn lại: trả `REMOTE_ADDR` (dòng 58).
- **Trường hợp biên:** `count = 0` không đọc header. Header có ít hơn `count` mục thì dùng `REMOTE_ADDR`.

---

### #219 `SpeakerLoginInfoForm.clean` — `person/interfaces/forms/auth.py:185-200` (CC 5)

- **Mục đích:** Yêu cầu nhập mật khẩu hiện tại khi đổi email hoặc mật khẩu.
- **Đầu ra:** `data`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `changes_login_data` đúng khi email đã đổi hoặc có mật khẩu mới (dòng 187).
  - **R2.** Thêm lỗi `pw_current_required` vào `old_password` khi: đang đổi thông tin đăng nhập, `old_password` trống, và chưa có lỗi ở `old_password` (dòng 188–199).

---

### #240 `build_session_mail_task_data` — `mail/domain/compose.py:37-51` (CC 4)

- **Mục đích:** Chuyển danh sách ngữ cảnh người nhận thành dữ liệu tác vụ nền (chỉ chứa khóa, không chứa đối tượng).
- **Đầu vào:** bắt buộc từ khóa `template`, `recipient_contexts`; `skip_queue=False`.
- **Đầu ra:** dict `template_id`, `recipients`, `skip_queue`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Mỗi người nhận có `speaker_id` (dòng 40).
  - **R2.** Nếu có bài trong ngữ cảnh: thêm `submission_id` (dòng 41–42).
  - **R3.** Nếu có slot trong ngữ cảnh: thêm `slot_id` (dòng 43–44).
  - **R4.** Trả dict với `template_id`, danh sách người nhận, và `skip_queue` (dòng 47–50).

---

### #241 `MailContext.render_placeholder` — `mail/domain/context.py:54-67` (CC 4)

- **Mục đích:** Render một placeholder, có cache và bọc lỗi.
- **Đầu ra:** giá trị đã render.
- **Ngoại lệ:** `FieldFetchBlocked` và `DatabaseError` được truyền lại. Các lỗi khác bị bọc thành `MailPlaceholderError` (dòng 60–65).
- **Quy tắc nghiệp vụ:**
  - **R1.** Có trong cache: trả giá trị đã cache (dòng 56–57).
  - **R2.** Render bằng `context_args`. `FieldFetchBlocked` hoặc `DatabaseError`: truyền lại (dòng 58–61).
  - **R3.** Lỗi khác: ném `MailPlaceholderError` với tên placeholder và tên lớp lỗi (dòng 62–65).
  - **R4.** Lưu vào cache và trả về (dòng 66–67).

---

### #242 `_validate_safe_extra_context` — `mail/domain/context.py:124-139` (CC 4)

- **Mục đích:** Chỉ cho phép giá trị đã được làm sạch trong `safe_extra_context`.
- **Ngoại lệ:** `TypeError` khi một giá trị không thuộc các kiểu cho phép (dòng 131–136).
- **Quy tắc nghiệp vụ:**
  - **R1.** `None` hoặc rỗng: không kiểm tra (dòng 125–126).
  - **R2.** Mỗi giá trị phải thuộc `SafeString`, `EmailAlternativeString`, `UrlString`, `int`, `float`, hoặc `Decimal` (dòng 127–130).
  - **R3.** Không thuộc các kiểu trên: ném `TypeError` với khóa và tên kiểu (dòng 131–136).

---

### #243 `mail_backend_for_event` — `mail/domain/smtp.py:39-57` (CC 4)

- **Mục đích:** Chọn backend gửi thư cho sự kiện.
- **Đầu vào:** `event`; `force_custom=False`.
- **Đầu ra:** `CustomSMTPBackend` hoặc `mailers.default`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Dùng SMTP riêng khi sự kiện bật `smtp_use_custom` hoặc `force_custom` (dòng 46).
  - **R2.** Timeout là 10 giây khi `force_custom`, không thì 600 giây (dòng 48–49).
  - **R3.** Các thông số host, port, tài khoản, mật khẩu, TLS, SSL lấy từ cấu hình sự kiện (dòng 50–55).
  - **R4.** Không dùng SMTP riêng: trả backend mặc định toàn cục (dòng 57).

---

### #244 `MailTemplateForm.__init__` — `mail/interfaces/forms/template.py:19-29` (CC 4)

- **Mục đích:** Dựng form mẫu thư, với ngôn ngữ và trường bắt buộc.
- **Ngoại lệ:** `TypeError` khi không có `event` (dòng 21–22).
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy `event` từ kwargs, nếu không có thì từ thuộc tính của lớp. Không có thì ném `TypeError` (dòng 20–22).
  - **R2.** Gán `locales` của sự kiện cho form (dòng 23–24).
  - **R3.** Nếu mẫu chưa gắn sự kiện, gắn sự kiện (dòng 26–27).
  - **R4.** Tiêu đề và nội dung bắt buộc (dòng 28–29).

---

### #245 `task_create_mails_for_template` — `mail/tasks.py:148-177` (CC 4)

- **Mục đích:** Tác vụ nền: tạo thư nháp từ một mẫu cho danh sách người nhận, và tùy chọn gửi ngay.
- **Đầu ra:** dict `count`, `render_failures`, `skip_queue`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy mẫu theo `template_id` không kiểm tra phạm vi (dòng 160).
  - **R2.** Trong phạm vi sự kiện, gọi `bulk_create_drafts` với callback tiến độ (dòng 162–165).
  - **R3.** `skip_queue`: gửi từng thư đã lưu bằng `send_draft`. Lỗi của một thư được ghi log và không dừng các thư khác (dòng 166–171).
  - **R4.** Trả kết quả (dòng 173–176).

---

### #251 `is_only_reviewer` — `person/rules.py:29-35` (CC 4)

- **Mục đích:** Quy tắc quyền: người dùng chỉ là reviewer, không có quyền thay đổi bài.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Người dùng rỗng hoặc vô danh: `False` (dòng 32–33).
  - **R2.** Đúng khi có quyền `is_reviewer` và không có `can_change_submissions` trong quyền của sự kiện (dòng 34–35).

---

### #252 `is_deletable_speaker_profile` — `person/rules.py:45-55` (CC 4)

- **Mục đích:** Quy tắc quyền: hồ sơ diễn giả có thể xóa hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không phải `SpeakerProfile`: `False` (dòng 48–49).
  - **R2.** Hồ sơ không do ban tổ chức quản lý: `False` (dòng 50–51).
  - **R3.** Có thuộc tính đếm bài đã annotate: đúng khi đếm bằng 0 (dòng 52–54).
  - **R4.** Còn lại: đúng khi không có bài nào (dòng 55).

---

### #284 `render_to_mail` — `mail/domain/render.py:61-102` (CC 3)

- **Mục đích:** Render chuỗi tiêu đề và nội dung thô thành `QueuedMail` chưa lưu, dùng cho thư ad-hoc.
- **Đầu ra:** `QueuedMail` chưa lưu.
- **Ngoại lệ:** `SendMailException` khi render gặp `KeyError` (dòng 93–96).
- **Quy tắc nghiệp vụ:**
  - **R1.** Thêm `event` vào ngữ cảnh (dòng 82).
  - **R2.** Trong ngôn ngữ đã chọn, dựng ngữ cảnh placeholder (dòng 83–86).
  - **R3.** Render tiêu đề và nội dung dạng thuần, và nội dung dạng HTML rồi xử lý qua `render_mail_body` (dòng 87–92).
  - **R4.** `KeyError`: ném `SendMailException` (dòng 93–96).
  - **R5.** Tiêu đề được cắt ngắn và bọc thành `FormattedString`. Trả `QueuedMail` với sự kiện, tiêu đề, nội dung, HTML, ngôn ngữ (dòng 98–101). Người nhận và người gửi không được đặt ở đây.

---

### #285 `MailSettingsForm.__init__` — `mail/interfaces/forms/config.py:86-90` (CC 3)

- **Mục đích:** Lưu mật khẩu SMTP đã có và hiển thị placeholder thay vì mật khẩu thật.
- **Tác dụng phụ:** đặt `stored_password`; có thể đổi `initial` của trường `smtp_password`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy mật khẩu đã lưu từ giá trị khởi tạo, hoặc chuỗi rỗng (dòng 88).
  - **R2.** Có mật khẩu đã lưu: đặt giá trị khởi tạo của trường mật khẩu là placeholder (dòng 89–90).

---

### #298 `set_verification_state` — `person/domain/verification.py:304-321` (CC 3)

- **Mục đích:** Quản trị viên đặt trạng thái xác minh email của tài khoản.
- **Ngoại lệ:** `ValueError` khi trạng thái không phải `VERIFIED` hoặc `UNVERIFIED` (dòng 309–311).
- **Tác dụng phụ:** lưu trạng thái; ghi nhật ký `pretalx.user.email.verification.set`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trạng thái không thuộc hai giá trị cho phép: `ValueError` (dòng 305–311).
  - **R2.** Trạng thái đã bằng giá trị mới: thoát, không làm gì (dòng 312–313).
  - **R3.** Đổi trạng thái, lưu, và ghi nhật ký với người thực hiện và trạng thái mới (dòng 314–320).

---

### #299 `UserForm._increment_rate_limit` — `person/interfaces/forms/auth.py:348-353` (CC 3)

- **Mục đích:** Tăng bộ đếm giới hạn tần suất của khóa hiện tại.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có khóa giới hạn: không làm gì (dòng 349).
  - **R2.** Có khóa: tăng bộ đếm trong cache (dòng 350–351).
  - **R3.** Khóa chưa có trong cache (`ValueError`): đặt bộ đếm bằng 1 với cửa sổ `LOGIN_RATE_LIMIT_WINDOW` (dòng 352–353).

---

### #300 `UserForm._clean_register` — `person/interfaces/forms/auth.py:377-397` (CC 3)

- **Mục đích:** Kiểm tra dữ liệu đăng ký: mật khẩu khớp và email chưa được dùng.
- **Đầu ra:** `data`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Mật khẩu và mật khẩu nhập lại khác nhau: lỗi ở `register_password_repeat` (dòng 378–382).
  - **R2.** Email đã tồn tại (`validate_email_unique` ném lỗi): tăng bộ đếm giới hạn tần suất để chống dò tìm người dùng, rồi thêm lỗi ở `register_email` (dòng 383–396).

---

### #301 `SpeakerAvailabilityForm.save` — `person/interfaces/forms/profile.py:200-209` (CC 3)

- **Mục đích:** Lưu lịch rảnh của diễn giả.
- **Đầu ra:** `self.speaker`, hoặc `None` khi không lưu được.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `cleaned_data` hoặc không có trường `availabilities`: trả `None` (dòng 201–205).
  - **R2.** Còn lại: lưu giá trị lịch rảnh cho diễn giả, rồi trả diễn giả (dòng 206–209).

---

### #351 `TrustedPlainMailTextPlaceholder.render` — `mail/domain/placeholders.py:165-166` (CC 2)

- **Mục đích:** Gọi hàm của placeholder với các đối số lấy từ ngữ cảnh.
- **Đầu ra:** giá trị hàm trả về.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi đối số khai báo, lấy `context[key]`. Thiếu khóa thì `KeyError` (dòng 166).

---

### #352 `BaseRichMailTextPlaceholder.explanation` (property) — `mail/domain/placeholders.py:196-197` (CC 2)

- **Mục đích:** Lời giải thích của placeholder.
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có giải thích: trả giải thích. Không có: chuỗi rỗng (dòng 197).

---

### #353 `render_template_to_mail` — `mail/domain/render.py:119-148` (CC 2)

- **Mục đích:** Tạo `QueuedMail` chưa lưu từ một `MailTemplate` đã lưu. Đây là đường an toàn chuẩn.
- **Đầu ra:** `QueuedMail` chưa lưu.
- **Ngoại lệ:** `ValueError` khi mẫu chưa được lưu (dòng 133–136).
- **Quy tắc nghiệp vụ:**
  - **R1.** Mẫu chưa lưu: `ValueError` (dòng 132–136).
  - **R2.** Gọi `render_to_mail` với tiêu đề, nội dung, sự kiện của mẫu (dòng 137–144).
  - **R3.** Gắn mẫu, địa chỉ trả lời, và bcc của mẫu vào thư (dòng 145–147). Trả thư (dòng 148).

---

### #354 `deliver_payload` — `mail/domain/smtp.py:202-238` (CC 2)

- **Mục đích:** Gửi đồng bộ một payload đã render qua SMTP.
- **Ngoại lệ:** truyền lại lỗi từ backend SMTP (không bắt ở đây).
- **Quy tắc nghiệp vụ:**
  - **R1.** Lọc địa chỉ người nhận. Không còn địa chỉ nào: kết thúc thành công, không gửi (dòng 223–225).
  - **R2.** Tính người gửi, địa chỉ trả lời, backend qua `resolve_envelope` (dòng 226).
  - **R3.** Dựng thư và gửi qua backend (dòng 227–238).

---

### #355 `expire_stale_mails_periodic` — `mail/receivers.py:15-20` (CC 2)

- **Mục đích:** Tác vụ định kỳ: hết hạn các thư xếp hàng đã cũ.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gọi `expire_stale_queued_mails` để lấy số thư đã hết hạn (dòng 18).
  - **R2.** Có thư hết hạn: ghi cảnh báo với số lượng (dòng 19–20).

---

### #356 `task_send_outbox_mails` — `mail/tasks.py:181-199` (CC 2)

- **Mục đích:** Tác vụ nền: gửi một lô thư từ hộp thư đi.
- **Đầu ra:** kết quả của `send_outbox_mails`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy sự kiện theo `event_id` không kiểm tra phạm vi (dòng 187–188).
  - **R2.** Lấy người thực hiện theo `requestor_id` nếu có, không thì `None` (dòng 189–191).
  - **R3.** Trong phạm vi sự kiện, gọi `send_outbox_mails` với các thư, người thực hiện, và callback tiến độ (dòng 193–198).

---

### #381 `UserForm.__init__` — `person/interfaces/forms/auth.py:281-303` (CC 2)

- **Mục đích:** Dựng form đăng nhập và đăng ký với các tùy chọn hiển thị.
- **Tác dụng phụ:** đặt các thuộc tính hiển thị; xóa trường `keep_logged_in` khi không phải ban tổ chức.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bỏ tham số `event` nếu có (dòng 293).
  - **R2.** Gán các thuộc tính `request`, `is_registration=False`, `hide_login`, `hide_register`, `no_buttons`, `password_reset_link`, `success_url` (dòng 294–300).
  - **R3.** Không phải ban tổ chức: xóa trường `keep_logged_in` (dòng 302–303).

---

### #382 `SpeakerProfileForm.clean_locale` — `person/interfaces/forms/profile.py:155-156` (CC 2)

- **Mục đích:** Chuẩn hóa ngôn ngữ: chuỗi rỗng thành `None`.
- **Đầu ra:** giá trị ngôn ngữ hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Giá trị truthy: trả giá trị. Giá trị falsy: trả `None` (dòng 156).

---

### #383 `ProfilePictureMixin.avatar_url` (cached_property) — `person/models/picture.py:42-50` (CC 2)

- **Mục đích:** URL avatar tương đối, dùng được trong HTML phục vụ từ mọi tên miền.
- **Đầu ra:** chuỗi URL, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có ảnh đại diện (`profile_picture_id` truthy): trả URL avatar của ảnh (dòng 49–50).
  - **R2.** Không có ảnh: hàm không có nhánh `return` tương ứng, nên trả `None` ngầm.
- **Ghi chú:** để lấy URL tuyệt đối dùng `get_avatar_url`.

---

### #384 `validate_username` — `person/models/user.py:63-69` (CC 2)

- **Mục đích:** Không cho tên người dùng chứa HTML hoặc đánh dấu.
- **Ngoại lệ:** `ValidationError` khi tên chứa đánh dấu (dòng 68–69).
- **Quy tắc nghiệp vụ:**
  - **R1.** Render tên bằng Markdown, bỏ thẻ `<p>` bao ngoài (dòng 66).
  - **R2.** Giải mã thực thể HTML (dòng 67).
  - **R3.** Kết quả khác giá trị gốc: ném `ValidationError` (dòng 68–69).

---

### #385 `User.get_initials` — `person/models/user.py:204-205` (CC 2)

- **Mục đích:** Chữ cái đầu của tên hiển thị, dùng cho avatar mặc định.
- **Đầu ra:** chuỗi in hoa.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tách tên hiển thị thành các từ, lấy ký tự đầu của tối đa hai từ đầu, ghép lại và in hoa (dòng 205).
- **Trường hợp biên:** tên hiển thị rỗng cho chuỗi rỗng.

## Đợt 14 — `api/` (24 unit trong mẫu 400)

Nguồn mã: `src/pretalx/api/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #21 `ApiPermission._has_permission` — `api/permissions.py:29-85` (CC 19)

- **Mục đích:** Kiểm tra quyền truy cập API qua nhiều tầng: token còn hiệu lực, token có quyền với sự kiện hoặc tổ chức, token có quyền với endpoint và phương thức, và người dùng có quyền đối tượng.
- **Đầu vào:** `view`, `obj`, `request` (có `event`, `organiser`, `auth`, `user`).
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có token và có sự kiện: token phải có quyền với sự kiện (`all_events` hoặc sự kiện nằm trong `limit_events`), nếu không thì `False` (dòng 39–41).
  - **R2.** Người dùng chỉ là reviewer và không được xem tên diễn giả trong giai đoạn này: `False` (dòng 46–49).
  - **R3.** Có token, không có sự kiện, có tổ chức, và token không có `all_events`: token phải bao phủ mọi sự kiện của tổ chức. Không có sự kiện nào hoặc còn sự kiện chưa được bao phủ thì `False` (dòng 50–63).
  - **R4.** Có token và endpoint: lấy hành động quyền (`log` đổi thành `retrieve`), token không có quyền endpoint với hành động này thì `False` (dòng 64–68).
  - **R5.** Endpoint chi tiết không có đối tượng: `True` (dòng 70–73). DRF gọi kiểm tra hai lần, lần đầu không có đối tượng.
  - **R6.** Lấy đối tượng quyền. Quyền bắt buộc lấy từ `permission_map` của view, không có thì lấy từ model theo hành động (dòng 75–84).
  - **R7.** Trả `request.user.has_perm(quyền, đối_tượng_quyền)` (dòng 85).
- **Trường hợp biên:** token không có sự kiện và không có tổ chức bỏ qua R1 đến R3, chỉ còn kiểm tra quyền người dùng.

---

### #50 `TalkSlotViewSet.get_queryset` — `api/views/schedule.py:312-379` (CC 14)

- **Mục đích:** Dựng queryset slot lịch cho API: slot công khai hoặc slot ban tổ chức, với nạp kèm dữ liệu theo hành động và tham số `expand`.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có sự kiện: trả queryset mặc định của lớp (dòng 313–314).
  - **R2.** Ban tổ chức: slot của lịch thuộc sự kiện. Không thì slot công khai (dòng 316–319).
  - **R3.** Nạp kèm phòng và lịch (dòng 320).
  - **R4.** `expand` có `submission` hoặc `submission.*`: bài được coi là mở rộng (dòng 321–325).
  - **R5.** Hành động `list`: nạp bài với các trường tối thiểu, hoặc đầy đủ khi mở rộng. Thêm prefetch bài, sự kiện bài, và sự kiện lịch (dòng 326–340).
  - **R6.** Hành động khác: `select_related` bài, sự kiện, loại bài, track, và sự kiện lịch (dòng 341–348).
  - **R7.** Mở rộng bài: thêm prefetch diễn giả đã sắp xếp, tag, tài nguyên (dòng 350–355).
  - **R8.** Mở rộng `track` hoặc `submission_type` được yêu cầu: `prefetch` (list) hoặc `select_related` (khác) (dòng 356–363).
  - **R9.** Không phải `list`: trả queryset (dòng 365–366).
  - **R10.** `list` không có bộ lọc nào được gửi: lọc theo lịch hiện tại. Không có lịch hiện tại thì kết quả rỗng (dòng 368–377).

---

### #60 `AnswerViewSet.perform_create` — `api/views/question.py:285-323` (CC 13)

- **Mục đích:** Tạo câu trả lời qua API: chọn giá trị theo kiểu câu hỏi, lưu, và ghi nhật ký khi có thay đổi.
- **Đầu vào:** `serializer` (đã hợp lệ).
- **Tác dụng phụ:** lưu câu trả lời; ghi nhật ký `.update` của đối tượng cha.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đối tượng là bài, diễn giả hoặc review, theo thứ tự ưu tiên (dòng 291).
  - **R2.** Giá trị: kiểu chọn một lấy phần tử đầu của `options` (hoặc `None`), kiểu nhiều lựa chọn lấy cả danh sách, kiểu file lấy `answer_file` hoặc `answer`, các kiểu khác lấy `answer` (dòng 294–302).
  - **R3.** Tìm câu trả lời hiện có theo bài, diễn giả, review, và lấy chuỗi cũ (dòng 304–307).
  - **R4.** Lưu câu trả lời qua `save_answer` và gán cho `serializer.instance` (dòng 309–312).
  - **R5.** Chưa có câu trả lời cũ, hoặc chuỗi đã đổi: ghi nhật ký `.update` với khóa `question-<pk>`, dữ liệu cũ (nếu có) và mới (dòng 314–322).
- **Ghi chú:** dòng 322 là dòng cuối của hàm, phần đóng lời gọi `log_action` nằm trong khoảng này.

---

### #86 `ReviewViewSet.get_queryset` — `api/views/review.py:109-161` (CC 11)

- **Mục đích:** Dựng queryset review cho API, nạp kèm dữ liệu theo tham số `expand`.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có sự kiện hoặc người dùng vô danh (trường hợp sinh tài liệu API): queryset rỗng (dòng 110–112).
  - **R2.** Review của các bài hiển thị được, có điểm, nạp kèm câu trả lời và lựa chọn (dòng 114–130). Sắp theo `pk`.
  - **R3.** `expand` có `submission*`: thêm track, loại bài, tài nguyên (dòng 131–135).
  - **R4.** `scores.category` được mở rộng: thêm prefetch giới hạn track của hạng mục (dòng 136–137).
  - **R5.** `submission.speakers` được mở rộng: prefetch bài của diễn giả, giới hạn bằng bài hiển thị (dòng 138–144).
  - **R6.** `submission.track`, `submission.submission_type`, `user` được mở rộng: `select_related` (dòng 145–150).
  - **R7.** `submission.tags`, `submission.assigned_reviewers`, `submission.speakers` được mở rộng: `prefetch_related`, với `submission.speakers` đổi thành `submission__speakers__user` (dòng 151–160).

---

### #112 `AnswerSerializer.validate` — `api/serializers/question.py:274-297` (CC 9)

- **Mục đích:** Kiểm tra dữ liệu câu trả lời theo câu hỏi: số lựa chọn, và phần mở rộng file.
- **Ngoại lệ:** `ValidationError` ở `options` hoặc `answer_file`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `options` và kiểu câu hỏi là nhiều lựa chọn: kiểm tra số lượng với giới hạn min và max. Lỗi được gắn ở `options` (dòng 277–283).
  - **R2.** Có `answer_file` và kiểu là file: lấy các phần mở rộng được phép từ loại file của câu hỏi (dòng 284–289). Phần mở rộng của file (chữ thường) không nằm trong danh sách thì báo lỗi ở `answer_file` (dòng 290–296).
  - **R3.** Trả `data` (dòng 297).

---

### #113 `SubmissionSerializer.get_resources` — `api/serializers/submission.py:280-289` (CC 9)

- **Mục đích:** Trả danh sách tài nguyên của bài trong API.
- **Đầu ra:** danh sách pk, hoặc dữ liệu serializer mở rộng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy `public_resources` từ ngữ cảnh, mặc định đúng (dòng 281).
  - **R2.** Lấy tài nguyên đã nạp sẵn có URL (dòng 283).
  - **R3.** Nếu chỉ lấy công khai: giữ tài nguyên công khai (dòng 284–285).
  - **R4.** Sắp theo liên kết, rỗng coi như `""` (dòng 286).
  - **R5.** Có serializer mở rộng cho `resources`: trả dữ liệu đã serialize (dòng 287–288). Không thì trả danh sách pk (dòng 289).

---

### #126 `SpeakerSerializer.get_answers` — `api/serializers/speaker.py:67-79` (CC 8)

- **Mục đích:** Trả danh sách câu trả lời của diễn giả, lọc theo câu hỏi dành cho diễn giả.
- **Đầu ra:** danh sách pk hoặc dữ liệu serializer mở rộng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có câu hỏi trong ngữ cảnh: trả `[]` (dòng 68–70).
  - **R2.** Lấy pk các câu hỏi có đích là diễn giả (dòng 71).
  - **R3.** Lọc câu trả lời đã nạp sẵn theo các pk đó, sắp theo vị trí câu hỏi (dòng 72–76).
  - **R4.** Có serializer mở rộng cho `answers`: trả dữ liệu đã serialize. Không thì trả danh sách pk (dòng 77–79).

---

### #127 `SubmissionViewSet.get_queryset` — `api/views/submission.py:258-295` (CC 8)

- **Mục đích:** Dựng queryset bài cho API, với các nạp kèm theo quyền người dùng và tham số `expand`.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có sự kiện: trả queryset mặc định (dòng 259–261).
  - **R2.** Luôn nạp kèm diễn giả đã sắp xếp, câu trả lời, slot hiện tại, tag, tài nguyên (dòng 263–270).
  - **R3.** `speakers` được mở rộng: nạp kèm câu trả lời của diễn giả. Với người có quyền thay đổi bài và sự kiện yêu cầu lịch rảnh: nạp kèm lịch rảnh (dòng 271–279).
  - **R4.** Có quyền thay đổi bài: nạp kèm review, người review được gán, lời mời (dòng 280–281).
  - **R5.** Queryset là bài có quyền xem của người dùng, nạp kèm các prefetch, sắp theo mã (dòng 282–286).
  - **R6.** Thêm prefetch câu trả lời mở rộng của bài và của diễn giả (dòng 287–290).
  - **R7.** Sự kiện bật đăng ký khán giả: gắn trạng thái đăng ký (dòng 291–294).

---

### #179 `SpeakerOrgaSerializer.__init__` — `api/serializers/speaker.py:115-124` (CC 6)

- **Mục đích:** Ẩn hoặc bắt buộc trường ảnh và lịch rảnh theo cấu hình CfP của sự kiện.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi trường `avatar` và `availabilities` có trong form: nếu CfP không bật yêu cầu thu thập thì xóa trường (dòng 118–122).
  - **R2.** Nếu CfP bắt buộc thu thập: đặt trường là bắt buộc (dòng 123–124).

---

### #180 `SubmissionSerializer.get_tags` — `api/serializers/submission.py:269-277` (CC 6)

- **Mục đích:** Trả tag của bài trong API.
- **Đầu ra:** danh sách pk hoặc dữ liệu serializer mở rộng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy `public_tags` từ ngữ cảnh, mặc định đúng (dòng 270).
  - **R2.** Lấy tag đã nạp sẵn (dòng 272).
  - **R3.** Nếu chỉ lấy công khai: giữ tag công khai (dòng 273–274).
  - **R4.** Có serializer mở rộng cho `tags`: trả dữ liệu đã serialize. Không thì trả danh sách pk (dòng 275–277).

---

### #181 `FeedbackViewSet.get_queryset` — `api/views/feedback.py:72-91` (CC 6)

- **Mục đích:** Dựng queryset phản hồi cho API.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Người dùng vô danh: queryset rỗng (dòng 73–74).
  - **R2.** Phản hồi của bài trong sự kiện, nạp kèm bài, sự kiện bài, diễn giả (dòng 76–78).
  - **R3.** `submission` được mở rộng: thêm loại bài và track của bài (dòng 79–80).
  - **R4.** `speaker` được mở rộng: thêm người dùng và ảnh đại diện của diễn giả (dòng 81–84).
  - **R5.** `submission.track` hoặc `submission.submission_type` được mở rộng: `select_related` với tiền tố `submission.` đổi thành `talk__` (dòng 85–90).

---

### #226 `TiebreakerOrderingFilter.get_ordering` — `api/filters/ordering.py:11-18` (CC 4)

- **Mục đích:** Thêm `pk` làm khóa sắp xếp phụ để kết quả ổn định khi các khóa khác bằng nhau.
- **Đầu ra:** danh sách khóa sắp xếp.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy khóa sắp xếp từ lớp cha, rỗng thì là danh sách rỗng (dòng 12).
  - **R2.** Nếu không có khóa nào trong `{pk, tên_trường_pk, attname_trường_pk}` xuất hiện (sau khi bỏ dấu `-`): thêm `pk` vào cuối (dòng 13–17).

---

### #258 `AnswerCreateSerializer.__init__` — `api/serializers/question.py:338-353` (CC 3)

- **Mục đích:** Giới hạn các lựa chọn của trường trong form tạo câu trả lời theo sự kiện và người dùng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có request, hoặc request không có sự kiện: thoát (dòng 341–342).
  - **R2.** Gán queryset cho `question` (câu hỏi người dùng được xem), `submission` (bài của sự kiện), `person` (người nộp của sự kiện, gồm cả người chưa có bài), `review` (review của sự kiện), và `options` (lựa chọn của câu hỏi trong sự kiện) (dòng 343–352).

---

### #259 `TalkSlotOrgaSerializer.validate_description` — `api/serializers/schedule.py:136-141` (CC 3)

- **Mục đích:** Không cho sửa mô tả của slot đã gắn bài.
- **Ngoại lệ:** `ValidationError` khi slot hiện có gắn bài (dòng 138–140).
- **Quy tắc nghiệp vụ:**
  - **R1.** Slot hiện có và có bài: lỗi (dòng 137–140).
  - **R2.** Còn lại: trả giá trị (dòng 141).

---

### #260 `QuestionViewSet.icon` — `api/views/question.py:138-146` (CC 3)

- **Mục đích:** Trả biểu tượng SVG của câu hỏi.
- **Đầu ra:** `HttpResponse` SVG, hoặc 404.
- **Quy tắc nghiệp vụ:**
  - **R1.** Câu hỏi không hiển thị biểu tượng, hoặc biểu tượng không có trong `PLATFORM_ICONS`: 404 (dòng 143–144).
  - **R2.** Còn lại: trả SVG với `image/svg+xml` (dòng 146).

---

### #261 `RoomViewSet.get_unversioned_serializer_class` — `api/views/room.py:62-65` (CC 3)

- **Mục đích:** Chọn serializer phòng: đầy đủ cho người có quyền, rút gọn cho các trường hợp còn lại.
- **Đầu ra:** lớp serializer.
- **Quy tắc nghiệp vụ:**
  - **R1.** Phương thức không an toàn (không phải GET/HEAD/OPTIONS), hoặc có quyền `update`: `RoomOrgaSerializer` (dòng 63–64).
  - **R2.** Còn lại: `RoomSerializer` (dòng 65).

---

### #314 `FeedbackWriteSerializer.__init__` — `api/serializers/feedback.py:26-30` (CC 2)

- **Mục đích:** Giới hạn bài và diễn giả có thể chọn khi ghi phản hồi trong sự kiện.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có sự kiện: `submission` chỉ chọn trong `event.talks`, `speaker` chỉ chọn trong `event.speakers` (dòng 28–30).

---

### #315 `MailTemplateSerializer.validate_subject` — `api/serializers/mail.py:22-25` (CC 2)

- **Mục đích:** Kiểm tra placeholder trong tiêu đề mẫu thư.
- **Ngoại lệ:** lỗi từ `validate_text_placeholders` khi placeholder không hợp lệ.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy mẫu hiện có, hoặc tạo mẫu mới gắn sự kiện (dòng 23).
  - **R2.** Kiểm tra tiêu đề theo placeholder của mẫu (dòng 24). Trả giá trị (dòng 25).

---

### #316 `AnswerOptionViewSet.get_queryset` — `api/views/question.py:184-194` (CC 2)

- **Mục đích:** Dựng queryset lựa chọn câu trả lời.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy các lựa chọn của câu hỏi người dùng được xem, và câu hỏi có kiểu chọn một hoặc nhiều lựa chọn (dòng 185–189).
  - **R2.** Nạp kèm câu hỏi, sự kiện câu hỏi, cấu hình CfP (dòng 189).
  - **R3.** Với `question.tracks` và `question.submission_types` được mở rộng: thêm prefetch tương ứng (dòng 190–193).

---

### #317 `AnswerOptionViewSet.get_unversioned_serializer_class` — `api/views/question.py:196-199` (CC 2)

- **Mục đích:** Chọn serializer lựa chọn theo hành động.
- **Quy tắc nghiệp vụ:**
  - **R1.** Hành động `create`: `AnswerOptionCreateSerializer` (dòng 197–198).
  - **R2.** Còn lại: serializer của lớp (dòng 199).

---

### #318 `ScheduleViewSet.release` — `api/views/schedule.py:174-198` (CC 2)

- **Mục đích:** Phát hành lịch WIP thành một phiên bản lịch có tên.
- **Đầu ra:** `Response` 201 với dữ liệu lịch đã phát hành.
- **Ngoại lệ:** `ValidationError` với lỗi `version` khi lịch đã được phát hành (dòng 190–193).
- **Tác dụng phụ:** tạo phiên bản lịch qua `freeze_schedule`, không gửi thư cho diễn giả.
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra dữ liệu gửi lên (dòng 176–177).
  - **R2.** Gọi `freeze_schedule` với tên phiên bản, người thực hiện, không thông báo diễn giả, và ghi chú (dòng 182–189).
  - **R3.** `ScheduleReleaseError`: báo lỗi phiên bản đã phát hành (dòng 190–193).
  - **R4.** Trả dữ liệu lịch đã phát hành, mã 201 (dòng 195–198).

---

### #319 `SpeakerViewSet.can_change_submissions` (cached_property) — `api/views/speaker.py:95-98` (CC 2)

- **Mục đích:** Cho biết người dùng có quyền sửa bài của sự kiện hay không.
- **Đầu ra:** giá trị của biểu thức `and`, có thể là `None` khi không có sự kiện.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có sự kiện: trả `None` (dòng 96).
  - **R2.** Có sự kiện: kiểm tra quyền `submission.orga_update_submission` trên sự kiện.

---

### #320 `SpeakerViewSet.get_serializer_context` — `api/views/speaker.py:117-130` (CC 2)

- **Mục đích:** Thêm ngữ cảnh cho serializer diễn giả: câu hỏi, bài, và cờ công khai tag và tài nguyên.
- **Đầu ra:** dict ngữ cảnh.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có sự kiện: trả ngữ cảnh gốc (dòng 119–120).
  - **R2.** Thêm câu hỏi của người dùng, bài của người dùng (dòng 121–124).
  - **R3.** Cờ công khai là `True` khi người dùng không có quyền liệt kê bài của sự kiện. Cờ này quyết định `public_tags` và `public_resources` (dòng 125–129).

---

### #321 `TeamViewSet.invite` — `api/views/team.py:107-121` (CC 2)

- **Mục đích:** Tạo lời mời vào nhóm qua API.
- **Đầu ra:** `Response` 201 với dữ liệu lời mời.
- **Ngoại lệ:** `ValidationError` khi `create_team_invite` ném lỗi, với thông điệp đầu tiên (dòng 115–116).
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra dữ liệu gửi lên, lấy email (dòng 109–111).
  - **R2.** Tạo lời mời cho nhóm và email (dòng 113–114).
  - **R3.** Trả dữ liệu lời mời, mã 201 (dòng 118–121).

## Đợt 15 — `common/` (25 unit CC 2–4 trong mẫu 400)

Nguồn mã: `src/pretalx/common/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Các unit CC ≥ 5 của `common/` sẽ làm ở đợt sau.

---

### #231 `settings_keys` — `common/log.py:96-106` (CC 4)

- **Mục đích:** Liệt kê khóa cấu hình của các form, dùng để ghi nhật ký thay đổi cài đặt.
- **Đầu vào:** `*forms` (các lớp form có `Meta`).
- **Đầu ra:** danh sách khóa.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi form: thêm `<đường_dẫn>.<tên>` cho từng cặp trong `json_fields` của `Meta` (dòng 99–102). Không có `json_fields` thì không thêm.
  - **R2.** Thêm `settings.<tên>` cho từng trường trong `hierarkey_fields` của `Meta` (dòng 103–105).

---

### #232 `drop_sensitive_keys` — `common/models/mixins.py:29-36` (CC 4)

- **Mục đích:** Xóa khóa nhạy cảm khỏi dữ liệu nhật ký, đệ quy vào dict lồng nhau.
- **Đầu ra:** dữ liệu đã lọc.
- **Quy tắc nghiệp vụ:**
  - **R1.** Dữ liệu là dict: giữ các khóa không nhạy cảm (theo `is_sensitive_key`), giá trị được lọc đệ quy (dòng 30–35).
  - **R2.** Dữ liệu không phải dict (kể cả list): trả nguyên, không đệ quy vào list (dòng 36).

---

### #235 `task_generate_thumbnails` — `common/tasks.py:34-51` (CC 4)

- **Mục đích:** Tác vụ nền: tạo lại các ảnh thu nhỏ của một ảnh.
- **Tác dụng phụ:** tạo file thumbnail; ghi log khi lỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy ảnh theo model, pk, trường. Không có ảnh: thoát (dòng 41–43).
  - **R2.** Với mỗi kích thước trong `THUMBNAIL_SIZES`: tạo thumbnail trong `scopes_disabled` (dòng 44–47).
  - **R3.** Lỗi `OSError`, `SyntaxError`, `ValueError`: ghi log cho kích thước và đường dẫn, rồi tiếp tục kích thước sau (dòng 48–50).

---

### #236 `times` — `common/templatetags/times.py:11-20` (CC 4)

- **Mục đích:** Bộ lọc template hiển thị số lần: "once", "twice", hoặc "N times".
- **Đầu ra:** chuỗi đã dịch.
- **Quy tắc nghiệp vụ:**
  - **R1.** `None`: chuỗi rỗng (dòng 13–14).
  - **R2.** Chuỗi của giá trị là `"1"`: "once" (dòng 16–17).
  - **R3.** `"2"`: "twice" (dòng 18–19).
  - **R4.** Còn lại: "{số} times" (dòng 20).

---

### #237 `detect_markdown` — `common/text/diff.py:32-36` (CC 4)

- **Mục đích:** Đoán một chuỗi có chứa cú pháp Markdown hay không, dựa trên mẫu biểu thức chính quy.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Rỗng hoặc không phải chuỗi: `False` (dòng 33–34).
  - **R2.** Còn lại: `True` nếu có ít nhất một mẫu trong `_MARKDOWN_INDICATORS` khớp (dòng 36).

---

### #239 `GenericVerifyView.render_result` — `common/views/verification.py:131-138` (CC 4)

- **Mục đích:** Render trang kết quả xác minh email.
- **Đầu ra:** `HttpResponse`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chỉ xác định email đích khi có người dùng và không có lỗi (dòng 133).
  - **R2.** Loại xác minh là thay đổi email (`KIND_CHANGE`): email đích là `pending_email`. Khác: `email` hiện tại (dòng 134).
  - **R3.** Dựng ngữ cảnh với lỗi, loại, email đích, rồi render (dòng 135–138).

---

### #266 `check_admin_email` — `common/checks.py:103-115` (CC 3)

- **Mục đích:** Kiểm tra hệ thống Django: cảnh báo khi chưa có địa chỉ quản trị.
- **Đầu ra:** danh sách `CheckMessage`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra theo ứng dụng (`app_configs`) có giá trị: không báo gì (dòng 104–105).
  - **R2.** Không có `ADMINS`: một thông báo mức INFO, mã `pretalx.I002` (dòng 106–114).
  - **R3.** Còn lại: danh sách rỗng.

---

### #267 `check_pillow_webp` — `common/checks.py:247-266` (CC 3)

- **Mục đích:** Kiểm tra hệ thống: cảnh báo khi Pillow không hỗ trợ WebP.
- **Đầu ra:** danh sách `CheckMessage`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra theo ứng dụng có giá trị: không báo gì (dòng 248–249).
  - **R2.** Pillow không có WebP: một cảnh báo mức WARNING, mã `pretalx.W005`, kèm gợi ý cài lại Pillow (dòng 252–265).
  - **R3.** Còn lại: danh sách rỗng.

---

### #268 `PretalxAdminEmailHandler.emit` — `common/exceptions.py:110-114` (CC 3)

- **Mục đích:** Không gửi email quản trị cho lỗi trang `/500`, để tránh gửi lặp.
- **Đầu ra:** kết quả của lớp cha, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bản ghi có request và đường dẫn là `/500`: không gửi, trả `None` (dòng 111–113).
  - **R2.** Còn lại: gọi `emit` của lớp cha (dòng 114).

---

### #272 `Command.build_room` — `common/management/commands/create_test_event.py:134-144` (CC 3)

- **Mục đích:** Tạo một phòng ngẫu nhiên cho sự kiện thử nghiệm.
- **Đầu ra:** `Room`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tên phòng: tên màu ngẫu nhiên, tách theo chữ hoa, nối lại bằng dấu cách (dòng 135–141).
  - **R2.** Tạo phòng với tên `<tên màu> Room` và vị trí là chữ số ngẫu nhiên (dòng 142–143).

---

### #273 `_score_prefix` — `common/receivers.py:29-33` (CC 3)

- **Mục đích:** Xác định tiền tố điểm của tên trường: `score_` hoặc `independent_score_`.
- **Đầu ra:** tiền tố, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Duyệt theo thứ tự `score_`, rồi `independent_score_`. Trả tiền tố đầu tiên khớp (dòng 30–32).
  - **R2.** Không khớp: `None` (dòng 33).
- **Trường hợp biên:** tên bắt đầu bằng `independent_score_` không khớp `score_`, vì tiền tố `score_` không phải là tiền tố của chuỗi đó.

---

### #274 `generate_script_tag` — `common/templatetags/vite.py:27-33` (CC 3)

- **Mục đích:** Sinh thẻ `<script>` tải tệp Vite, trỏ đến máy chủ phát triển hoặc thư mục tĩnh.
- **Đầu ra:** chuỗi HTML.
- **Quy tắc nghiệp vụ:**
  - **R1.** Ghép các thuộc tính thành chuỗi `key="value"` cách nhau bằng dấu cách (dòng 28).
  - **R2.** Chế độ phát triển Vite: `src` là `VITE_DEV_SERVER` nối với đường dẫn (dòng 29–30).
  - **R3.** Còn lại: `src` là `STATIC_URL` nối với đường dẫn (dòng 31–32).
  - **R4.** Trả thẻ `<script>` (dòng 33).

---

### #275 `get_database_info` — `common/update_check.py:35-46` (CC 3)

- **Mục đích:** Lấy loại và phiên bản cơ sở dữ liệu cho dữ liệu đo từ xa kiểm tra cập nhật. Lỗi không được làm hỏng việc kiểm tra cập nhật.
- **Đầu ra:** dict `type`, `version`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Mặc định cả hai là `"unknown"` (dòng 38–39).
  - **R2.** Lấy `vendor` và `version` từ kết nối cơ sở dữ liệu (dòng 40–42).
  - **R3.** Mọi lỗi: ghi log mức debug, giữ giá trị mặc định (dòng 43–44).
  - **R4.** Trả dict (dòng 46).

---

### #276 `error_view` — `common/views/errors.py:106-123` (CC 3)

- **Mục đích:** Trả hàm xử lý lỗi cho mã trạng thái, dùng để xem trước và kiểm thử trang lỗi.
- **Đầu ra:** hàm view.
- **Quy tắc nghiệp vụ:**
  - **R1.** Mã `4031`: trả hàm xử lý lỗi CSRF (dòng 109–110).
  - **R2.** Mã `500`: trả hàm xử lý lỗi 500 (dòng 111–112).
  - **R3.** Mã `400`, `403`, `404`: tạo ngoại lệ tương ứng (`SuspiciousOperation`, `PermissionDenied`, `Http404`) và trả hàm bọc gọi handler với ngoại lệ đó (dòng 113–122).
- **Trường hợp biên:** mã khác 4031, 500, 400, 403, 404 gây `KeyError` ở dòng 118.

---

### #280 `LargeResultSetPaginator.page` — `common/views/pagination.py:56-63` (CC 3)

- **Mục đích:** Phân trang tập kết quả lớn bằng cách lấy thêm một bản ghi để biết có trang sau hay không, không cần đếm toàn bộ.
- **Đầu vào:** `number`.
- **Đầu ra:** trang.
- **Ngoại lệ:** `EmptyPage` khi trang sau trang đầu không có kết quả (dòng 60–61).
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra và chuẩn hóa số trang (dòng 57).
  - **R2.** Lấy `per_page + 1` bản ghi bắt đầu từ vị trí của trang (dòng 58–59).
  - **R3.** Không có bản ghi và trang lớn hơn 1: `EmptyPage` (dòng 60–61).
  - **R4.** Có trang sau khi số bản ghi lớn hơn `per_page` (dòng 62). Trả trang với `per_page` bản ghi đầu và cờ trang sau (dòng 63).

---

### #281 `_is_samesite_referer` — `common/views/redirect.py:17-28` (CC 3)

- **Mục đích:** Kiểm tra header Referer có cùng nguồn (scheme và host) với request, để chỉ chuyển hướng về trang cùng trang web.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có header `referer`: `False` (dòng 19–20).
  - **R2.** Phân tích URL. Thiếu scheme hoặc netloc: `False` (dòng 25–26).
  - **R3.** Còn lại: đúng khi (scheme, netloc) của Referer bằng (scheme, host) của request (dòng 28).

---

### #326 `_save_image_as_webp` — `common/image.py:76-103` (CC 2)

- **Mục đích:** Lưu ảnh PIL thành WebP vào trường ảnh một cách an toàn khi có tác vụ nền xử lý ảnh cũ.
- **Đầu ra:** `True` khi đã lưu vào bản ghi, `False` khi file cũ đã bị thay thế và file mới bị xóa.
- **Tác dụng phụ:** ghi file; cập nhật bản ghi trong transaction; có thể xóa file mới.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lưu ảnh dạng WebP chất lượng 95, nén tối đa, không mất dữ liệu (dòng 78–85).
  - **R2.** Lưu file vào trường, chưa lưu bản ghi (dòng 86–87).
  - **R3.** Trong transaction, khóa dòng và lấy tên file nguồn hiện tại (dòng 91–98).
  - **R4.** Tên file hiện tại trùng tên file nguồn (không có ảnh mới được tải lên trong lúc xử lý): cập nhật bản ghi và trả `True` (dòng 99–101).
  - **R5.** Còn lại: xóa file vừa lưu và trả `False` (dòng 102–103).

---

### #327 `get_thumbnail_field_name` — `common/image.py:187-191` (CC 2)

- **Mục đích:** Tên trường thumbnail cho một kích thước.
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bắt đầu bằng `<tên_trường>_thumbnail` (dòng 188).
  - **R2.** Kích thước khác `default`: thêm `_<kích_thước>` (dòng 189–190).

---

### #328 `SessionValidityMiddleware.__call__` — `common/middleware/security.py:64-65` (CC 2)

- **Mục đích:** Middleware: chuyển hướng nếu phiên không hợp lệ, không thì tiếp tục.
- **Đầu ra:** kết quả của `_gate`, hoặc của middleware kế tiếp.
- **Quy tắc nghiệp vụ:**
  - **R1.** `_gate` trả giá trị truthy (phản hồi chặn): trả giá trị đó (dòng 65).
  - **R2.** Còn lại: gọi middleware kế tiếp (dòng 65).

---

### #329 `SessionValidityMiddleware.login_url` (staticmethod) — `common/middleware/security.py:95-97` (CC 2)

- **Mục đích:** URL đăng nhập để chuyển hướng khi phiên không hợp lệ.
- **Đầu ra:** chuỗi URL.
- **Quy tắc nghiệp vụ:**
  - **R1.** Request có sự kiện: URL đăng nhập của ban tổ chức sự kiện (dòng 96–97).
  - **R2.** Không có sự kiện: URL `orga:login` (dòng 97).

---

### #330 `CachedFile.session_key_for_request` (staticmethod) — `common/models/file.py:44-46` (CC 2)

- **Mục đích:** Khóa phiên để gắn file cache với phiên hiện tại.
- **Đầu ra:** chuỗi hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Phiên có `session_key`: trả `<session_key>!<salt>` (dòng 45–46).
  - **R2.** Không có: `None` (không có `return` tương ứng).

---

### #331 `ActivityLog.json_data` (cached_property) — `common/models/log.py:62-64` (CC 2)

- **Mục đích:** Dữ liệu nhật ký dạng dict, không bao giờ là `None`.
- **Đầu ra:** dict.
- **Quy tắc nghiệp vụ:**
  - **R1.** `data` truthy: trả `data`. Còn lại: `{}` (dòng 64).

---

### #340 `title_segment` — `common/templatetags/page_title.py:10-13` (CC 2)

- **Mục đích:** Bộ lọc template: chuẩn hóa một đoạn tiêu đề trang và thêm dấu phân cách.
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bỏ khoảng trắng đầu cuối, bỏ hậu tố `::`, bỏ khoảng trắng lần nữa (dòng 12).
  - **R2.** Còn nội dung: `<nội_dung> :: `. Rỗng: chuỗi rỗng (dòng 13).

---

### #341 `render_markdown_plaintext` — `common/templatetags/rich_text.py:377-382` (CC 2)

- **Mục đích:** Chuyển Markdown thành văn bản thuần, không có thẻ HTML.
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Văn bản rỗng: chuỗi rỗng (dòng 379–380).
  - **R2.** Còn lại: render Markdown thành HTML, làm sạch hết thẻ, bỏ khoảng trắng đầu cuối (dòng 381–382).

---

### #342 `_channel_luminance` — `common/ui.py:112-113` (CC 2)

- **Mục đích:** Độ sáng tương đối của một kênh màu (công thức WCAG), dùng để tính độ tương phản.
- **Đầu vào:** `c`: giá trị kênh đã chuẩn hóa về [0, 1].
- **Đầu ra:** số thực.
- **Quy tắc nghiệp vụ:**
  - **R1.** `c <= 0.03928`: `c / 12.92` (dòng 113).
  - **R2.** Còn lại: `((c + 0.055) / 1.055) ** 2.4` (dòng 113).

## Đợt 16 — 25 unit CC thấp còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #257 `version_prefix` — `agenda/views/widget.py:65-71` (CC 3)

- **Mục đích:** Khóa phiên bản cho cache trang không có phiên bản, để cache bị vô hiệu khi phát hành lịch mới.
- **Đầu vào:** `request`, `event`; `version=None`.
- **Đầu ra:** chuỗi phiên bản, hoặc `version`, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `version` và sự kiện có lịch hiện tại: trả `version` của lịch hiện tại (dòng 69–70).
  - **R2.** Còn lại: trả `version` truyền vào (dòng 71).

---

### #282 `EventWizardOrganiserForm.submitted_organiser` (property) — `event/interfaces/forms/event.py:504-512` (CC 3)

- **Mục đích:** Lấy tổ chức người dùng đã chọn trong form tạo sự kiện, khi form được gửi.
- **Đầu ra:** đối tượng tổ chức, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Form chưa được gửi (`is_bound` sai): `None` (dòng 505–506).
  - **R2.** Làm sạch trường `organiser` từ dữ liệu gửi lên và trả kết quả (dòng 507–510).
  - **R3.** Lỗi `ValidationError`: `None` (dòng 511–512).

---

### #283 `can_change_any_organiser_settings` — `event/rules.py:67-70` (CC 3)

- **Mục đích:** Quy tắc quyền: người dùng có thể đổi thiết lập của một tổ chức nào đó hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Quản trị viên: `True`.
  - **R2.** Còn lại: `True` nếu có một nhóm của người dùng có quyền `can_change_organiser_settings` (dòng 68–69).

---

### #287 `TestMailView.post` — `orga/views/admin.py:69-106` (CC 3)

- **Mục đích:** Quản trị viên gửi thư thử để kiểm tra cấu hình email hệ thống.
- **Đầu ra:** `redirect` về bảng điều khiển quản trị.
- **Tác dụng phụ:** gửi thư thử tới các địa chỉ quản trị; đặt thông báo.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có địa chỉ quản trị trong `settings.ADMINS`: báo lỗi và chuyển hướng (dòng 70–78).
  - **R2.** Gửi thư thử đồng bộ tới mọi địa chỉ quản trị (dòng 80–94). Thành công: báo thành công kèm danh sách địa chỉ (dòng 95–100).
  - **R3.** Lỗi `OSError` hoặc `SMTPException`: báo lỗi kèm nội dung lỗi (dòng 101–104).
  - **R4.** Luôn chuyển hướng về bảng điều khiển (dòng 106).

---

### #288 `VerifyView.get_success_url` — `orga/views/auth.py:83-87` (CC 3)

- **Mục đích:** URL chuyển tới sau khi xác minh tài khoản.
- **Đầu ra:** URL.
- **Quy tắc nghiệp vụ:**
  - **R1.** Người đang đăng nhập là người được xác minh: lấy và xóa `verification_next` trong phiên, nếu không có thì trang danh sách sự kiện (dòng 85–86).
  - **R2.** Khác người: URL đăng nhập với đích là trang danh sách sự kiện (dòng 87).

---

### #290 `TeamMemberDelete.post` — `orga/views/organiser.py:289-304` (CC 3)

- **Mục đích:** Xóa một thành viên khỏi nhóm trong một transaction, rồi báo các cảnh báo quyền truy cập.
- **Đầu ra:** `redirect` về `action_back_url`.
- **Tác dụng phụ:** xóa thành viên khỏi nhóm; đặt thông báo.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trong transaction: xóa thành viên, kiểm tra quyền truy cập của tổ chức, báo thành công (dòng 291–297).
  - **R2.** `ValidationError` hoặc `IntegrityError`: báo lỗi và chuyển hướng ngay, không báo cảnh báo (dòng 298–300).
  - **R3.** Thành công: với mỗi cảnh báo quyền truy cập, báo cảnh báo (dòng 302–303). Chuyển hướng (dòng 304).

---

### #291 `OrganiserDetail.get_context_data` — `orga/views/organiser.py:336-343` (CC 3)

- **Mục đích:** Thêm nút hành động vào trang chi tiết tổ chức.
- **Đầu ra:** dict ngữ cảnh.
- **Quy tắc nghiệp vụ:**
  - **R1.** Người dùng là quản trị viên và request có tổ chức: thêm nút xóa vào `submit_buttons_extra` (dòng 338–341).
  - **R2.** Luôn đặt `submit_buttons` là một nút mặc định (dòng 342).

---

### #304 `redeem_access_code` — `submission/domain/access_code.py:24-36` (CC 3)

- **Mục đích:** Dùng một lần mã truy cập người nộp, với khóa dòng để hai lần dùng đồng thời không vượt số lần tối đa.
- **Đầu vào:** `access_code`.
- **Ngoại lệ:** `SubmissionError` khi mã không còn dùng được (dòng 31–32).
- **Tác dụng phụ:** tăng `redeemed` trong DB; làm mới `redeemed` của đối tượng truyền vào.
- **Quy tắc nghiệp vụ:**
  - **R1.** Khóa dòng của mã. Không tìm thấy hoặc `redemptions_valid` sai: lỗi (dòng 26–32).
  - **R2.** Tăng `redeemed` lên một bằng cập nhật nguyên tử (dòng 33–35).
  - **R3.** Làm mới trường `redeemed` của đối tượng (dòng 36).

---

### #311 `event_uses_feedback` — `agenda/rules.py:88-90` (CC 2)

- **Mục đích:** Quy tắc quyền: sự kiện có bật phản hồi hay không.
- **Đầu ra:** giá trị của biểu thức `and`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy sự kiện từ đối tượng nếu có thuộc tính `event`, không thì dùng chính đối tượng (dòng 89).
  - **R2.** Sự kiện rỗng: trả sự kiện đó. Có sự kiện: trả cờ `use_feedback` (dòng 90).

---

### #312 `draw_ascii_schedule` — `agenda/views/ascii.py:249-252` (CC 2)

- **Mục đích:** Vẽ lịch dạng văn bản ASCII.
- **Đầu vào:** `data`; `output_format="table"`.
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Định dạng `list`: vẽ danh sách (dòng 250–251).
  - **R2.** Còn lại: vẽ lưới với độ rộng cột 20 (dòng 252).

---

### #313 `SignupMixin.dispatch` — `agenda/views/talk.py:319-326` (CC 2)

- **Mục đích:** Chỉ cho người đã đăng nhập đăng ký tham dự bài nói; người chưa đăng nhập được chuyển tới đăng nhập, kèm mốc `signup`.
- **Đầu ra:** `redirect`, hoặc kết quả `dispatch` của lớp cha.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chưa đăng nhập: chuyển tới URL đăng nhập có đích là trang bài và mốc `signup` (dòng 320–325).
  - **R2.** Đã đăng nhập: gọi `dispatch` của lớp cha (dòng 326).

---

### #349 `EventForm._init_attendee_signup_fields` — `event/interfaces/forms/event.py:250-268` (CC 2)

- **Mục đích:** Điền queryset và giá trị khởi tạo cho các trường đăng ký khán giả của form sự kiện.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trường `attendee_signup_types` có queryset là loại bài của sự kiện, và giá trị khởi tạo là các loại có `attendee_signup_required` (dòng 251–258).
  - **R2.** Không bật `use_tracks`: xóa trường `attendee_signup_tracks` (dòng 260–261).
  - **R3.** Bật `use_tracks`: trường có queryset là track của sự kiện, và giá trị khởi tạo là các track có `attendee_signup_required` (dòng 262–266).

---

### #350 `BaseEventExtraLinkFormSet.save_new` — `event/interfaces/forms/event.py:429-434` (CC 2)

- **Mục đích:** Lưu liên kết bổ sung mới, gắn vai trò của formset.
- **Đầu ra:** đối tượng liên kết.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tạo đối tượng với `commit=False`, gán `role` của formset (dòng 430–431).
  - **R2.** `commit` đúng: lưu đối tượng (dòng 432–433). Trả đối tượng (dòng 434).

---

### #357 `ReviewAssignImportForm.clean_import_file` — `orga/forms/review.py:243-249` (CC 2)

- **Mục đích:** Kiểm tra tệp JSON nhập phân công review.
- **Đầu ra:** dữ liệu JSON đã phân tích.
- **Ngoại lệ:** `ValidationError` với thông điệp JSON khi tệp không đọc được hoặc không phải UTF-8 hợp lệ (dòng 247–248).
- **Quy tắc nghiệp vụ:**
  - **R1.** Phân tích JSON từ tệp đã tải lên (dòng 244–246).
  - **R2.** Lỗi `ValueError` hoặc `UnicodeDecodeError`: ném lỗi xác thực (dòng 247–248).
  - **R3.** Trả dữ liệu (dòng 249).

---

### #358 `RemoveSpeakerForm.__init__` — `orga/forms/submission.py:45-48` (CC 2)

- **Mục đích:** Chỉ hiện tùy chọn xóa hồ sơ diễn giả khi người dùng có quyền.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `can_delete_profile`: xóa trường `delete_profile` (dòng 47–48).

---

### #359 `AddSpeakerForm._render_invite` — `orga/forms/submission.py:135-154` (CC 2)

- **Mục đích:** Dựng tiêu đề và nội dung thư mời diễn giả từ mẫu, theo ngôn ngữ chỉ định.
- **Đầu vào:** `locale`.
- **Đầu ra:** dict `subject`, `text` (và các khóa tiếp theo trong phần không hiển thị).
- **Quy tắc nghiệp vụ:**
  - **R1.** Ngữ cảnh gồm sự kiện, và bài nếu có (dòng 136–138).
  - **R2.** Trong ngôn ngữ chỉ định: lấy ngữ cảnh thư, điền placeholder cho tiêu đề và nội dung của mẫu mời, không báo lỗi khi thiếu placeholder (`raise_on_missing=False`) (dòng 139–151).

---

### #360 `add_html_below_session_pages` — `orga/receivers.py:37-45` (CC 2)

- **Mục đích:** Tín hiệu: thêm đoạn HTML tùy chỉnh dưới trang bài trong lịch công khai.
- **Đầu ra:** HTML đã render, hoặc chuỗi rỗng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy văn bản `agenda_session_below` trong cài đặt hiển thị (dòng 40–42).
  - **R2.** Có văn bản: trả văn bản đã render Markdown (dòng 43–44). Không có: chuỗi rỗng (dòng 45).

---

### #368 `RecoverView.dispatch` — `orga/views/auth.py:126-131` (CC 2)

- **Mục đích:** Khôi phục mật khẩu: nếu token không tương ứng người dùng nào, hiển thị trang token không hợp lệ.
- **Đầu ra:** kết quả `token_invalid`, hoặc `dispatch` của lớp cha.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy người dùng từ token. Không tồn tại (`DoesNotExist`): trả `token_invalid()` (dòng 127–130).
  - **R2.** Còn lại: gọi `dispatch` của lớp cha (dòng 131).

---

### #372 `EventReviewSettings.scores_formset` (cached_property) — `orga/views/event.py:423-439` (CC 2)

- **Mục đích:** Dựng formset các hạng mục điểm review của sự kiện.
- **Đầu ra:** đối tượng formset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tạo lớp formset inline cho `ReviewScoreCategory`, cho phép xóa, không có form thêm sẵn (dòng 424–431).
  - **R2.** Dữ liệu POST chỉ gắn khi yêu cầu là POST (dòng 433).
  - **R3.** Queryset là hạng mục của sự kiện, nạp kèm điểm. Tiền tố `scores` (dòng 434–438).

---

### #390 `talks_for_event` — `submission/domain/queries/submission.py:178-185` (CC 2)

- **Mục đích:** Các bài có slot trong lịch đã phát hành hiện tại của sự kiện.
- **Đầu ra:** queryset bài đã sắp xếp diễn giả, hoặc queryset rỗng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có lịch hiện tại: bài của lịch đó, sắp xếp diễn giả (dòng 183–184).
  - **R2.** Chưa có lịch phát hành: queryset rỗng (dòng 185).

---

### #391 `recalculate_event_scores` — `submission/domain/review.py:47-51` (CC 2)

- **Mục đích:** Tính lại điểm của mọi review trong sự kiện.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi review của sự kiện, nạp kèm sự kiện và track của bài, gọi `update_review_score` (dòng 48–51).

---

### #392 `propagate_default_duration` — `submission/domain/submission_type.py:9-13` (CC 2)

- **Mục đích:** Khi loại bài có thời lượng mặc định, áp thời lượng đó cho các bài chưa có thời lượng riêng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi bài của loại có `duration` rỗng, nạp kèm sự kiện và loại bài, rồi gọi `update_duration` (dòng 10–13).

---

### #393 `question_scope_filters` — `submission/interfaces/filters.py:261-287` (CC 2)

- **Mục đích:** Dựng danh sách bộ lọc cho phạm vi người nhận câu hỏi: vai trò, track, loại bài.
- **Đầu vào:** `context`.
- **Đầu ra:** danh sách bộ lọc.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bộ lọc `role` có hai lựa chọn: diễn giả được chấp nhận hoặc xác nhận, và diễn giả đã xác nhận (dòng 263–271).
  - **R2.** Bộ lọc `track` có queryset là track của sự kiện nếu sự kiện có track đang hoạt động, không thì rỗng (dòng 272–279).
  - **R3.** Bộ lọc `submission_type` có queryset là loại bài của sự kiện, không hiển thị màu (dòng 280–285).

---

### #394 `ResourcesFilter.filter` — `submission/interfaces/filters.py:392-396` (CC 2)

- **Mục đích:** Lọc bài theo việc có tài nguyên đang hoạt động hay không.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Xây dựng subquery tồn tại của tài nguyên đang hoạt động gắn với bài (dòng 393–395).
  - **R2.** Giá trị lọc truthy: giữ bài có tài nguyên đang hoạt động. Ngược lại: giữ bài không có (dòng 396).

---

### #395 `_locale_choices` — `submission/interfaces/filters.py:406-411` (CC 2)

- **Mục đích:** Tạo lựa chọn ngôn ngữ nội dung cho bộ lọc, kèm số bài mỗi ngôn ngữ.
- **Đầu ra:** danh sách `FilterChoice`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đếm bài theo `content_locale` trong phạm vi bài của bộ lọc (dòng 407).
  - **R2.** Với mỗi ngôn ngữ nội dung đặt tên của sự kiện: tạo lựa chọn với số đếm, mặc định 0 (dòng 408–410).

---

### Ghi chú chung

- Các unit CC thấp của đợt này đều có một nhánh điều kiện đơn giản, nên phần *Quy tắc nghiệp vụ* ngắn.
- Số đếm ở `_locale_choices` và `question_scope_filters` phụ thuộc vào hàm trợ giúp bên ngoài (`submission_field_counts`, `_scoped_submissions`) không có trong đợt này, nên không mô tả chi tiết.

## Đợt 17 — 22 unit CC thấp còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #182 `RequestRequire.get_help_text` — `cfp/forms.py:161-181` (CC 6)

- **Đã có đặc tả:** đây là cùng một hàm với **U-02** trong Đợt 1, cùng dòng mã. Xem đặc tả đầy đủ tại U-02 (quy tắc R1–R4, bảng trường hợp biên, và ngoại lệ `KeyError` khi `count_in` không hợp lệ).

---

### #201 `event_talk_urls` — `agenda/html_export.py:83-90` (CC 5)

- **Mục đích:** Sinh lần lượt các URL công khai cần đưa vào bản xuất HTML của lịch.
- **Đầu ra:** generator các chuỗi URL.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi bài trong sự kiện: sinh URL công khai và URL iCal của bài (dòng 84–86).
  - **R2.** Với mỗi tài nguyên công khai của bài: nếu có file và file có URL thì sinh URL của file (dòng 88–90). Tài nguyên chỉ có liên kết không được sinh.

---

### #203 `RequestRequire.validate_field_length` — `cfp/forms.py:184-195` (CC 5)

- **Đã có đặc tả:** đây là cùng một hàm với **U-01** trong Đợt 1, cùng dòng mã. Xem đặc tả đầy đủ tại U-01.

---

### #205 `TableExport.config` (property) — `common/models/exports.py:65-73` (CC 5)

- **Mục đích:** Cấu hình xuất dạng dict để truyền cho trình xuất bảng.
- **Đầu ra:** dict gồm `table`, `columns`, `ordering`, `filters`, `serializer`, `serializer_options`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `columns` và `ordering` là danh sách sao chép, rỗng khi trường là `None` (dòng 68–69).
  - **R2.** `filters` và `serializer_options` là dict sao chép, rỗng khi trường là `None` (dòng 70, 72).
  - **R3.** `table` và `serializer` lấy nguyên giá trị trường (dòng 67, 71).

---

### #206 `StaleTolerantGenericForeignKeyDescriptor.__get__` — `common/models/fields.py:44-54` (CC 5)

- **Mục đích:** Đọc khóa generic an toàn khi đối tượng đích đã bị xóa, không ném lỗi.
- **Đầu ra:** đối tượng đích, hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đối tượng có model đã không còn tồn tại (`_model_is_gone`): đặt cache là `None` và trả `None` (dòng 45–47).
  - **R2.** Chế độ nạp là `FETCH_RAISE`: tạm đổi sang `FETCH_ONE` để đọc, rồi khôi phục `FETCH_RAISE` trong `finally` (dòng 48–53).
  - **R3.** Còn lại: đọc bình thường qua lớp cha (dòng 54).

---

### #210 `task_process_image` — `common/tasks.py:18-30` (CC 5)

- **Mục đích:** Tác vụ nền: xử lý một ảnh (tối ưu, và tùy chọn tạo thumbnail).
- **Tác dụng phụ:** ghi file ảnh đã xử lý; ghi log khi lỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy ảnh theo model, pk, trường. Không có ảnh, hoặc tên ảnh không khớp `name` khi truyền vào: thoát (dòng 23–25).
  - **R2.** Xử lý ảnh trong `scopes_disabled` (dòng 26–28).
  - **R3.** Lỗi `OSError`, `SyntaxError`, `ValueError`: ghi log và kết thúc (dòng 29–30).

---

### #211 `apply_date_edit` — `event/domain/event.py:361-391` (CC 5)

- **Mục đích:** Xử lý khi ban tổ chức sửa ngày bắt đầu hoặc kết thúc sự kiện. Chỉ tác động lên lịch WIP.
- **Tác dụng phụ:** dời slot nếu sự kiện được dời; bỏ lịch các slot nằm ngoài khoảng mới nếu sự kiện bị rút ngắn; cập nhật các lịch rảnh nằm ngoài khoảng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lịch WIP không có slot có giờ bắt đầu: thoát (dòng 367–368).
  - **R2.** Tính độ lệch ngày bắt đầu và kết thúc. Đánh dấu `shortened` khi khoảng ngày mới ngắn hơn khoảng cũ (dòng 369–373).
  - **R3.** Cả hai độ lệch khác 0 (sự kiện được dời): dời mọi slot theo độ lệch ngày bắt đầu (dòng 375–377).
  - **R4.** `shortened`: bỏ lịch mọi slot có ngày bắt đầu nằm ngoài khoảng ngày mới, và xử lý lịch rảnh của sự kiện nằm ngoài khoảng (dòng 383–390).
  - **R5.** Sự kiện dài hơn hoặc không đổi khoảng: không làm gì thêm, có chú thích giải thích lý do (dòng 379–382).
- **Ghi chú:** dòng 388–390 là phần đầu của lời gọi `Availability.objects.filter(...)`. Các thao tác cụ thể sau đó nằm ngoài khoảng dòng của hàm đã cho.

---

### #212 `user_teams_in_organiser` — `event/domain/queries/team.py:54-67` (CC 5)

- **Mục đích:** Lấy các nhóm của người dùng trong một tổ chức, có thể lọc thêm theo trường của nhóm.
- **Đầu vào:** `user`, `organiser`; `**filters` (ví dụ `can_change_teams=True`).
- **Đầu ra:** danh sách nhóm.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nhóm phải thuộc tổ chức (so khớp `organiser_id`) (dòng 65).
  - **R2.** Mọi cặp `trường=giá_trị` trong `filters` phải khớp với nhóm (dòng 66). Không có `filters` thì điều kiện này luôn đúng.

---

### #213 `can_view_speaker_names` — `orga/rules.py:8-18` (CC 5)

- **Mục đích:** Quy tắc quyền: reviewer có được xem tên diễn giả hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy các nhóm reviewer của người dùng trong sự kiện (dòng 12–13).
  - **R2.** Có nhóm reviewer và mọi nhóm đều bật `force_hide_speaker_names`: `False` (dòng 14–15).
  - **R3.** Còn lại: đúng khi có giai đoạn review đang bật và giai đoạn đó cho phép xem tên diễn giả (dòng 16–17).
- **Ghi chú:** hàm chỉ dùng với người dùng không có quyền thay đổi.

---

### #220 `search_submissions` — `submission/domain/queries/submission.py:91-116` (CC 5)

- **Mục đích:** Tìm tự do trên bài nộp, có tôn trọng ẩn danh khi người xem không được xem diễn giả.
- **Đầu vào:** `qs`, `query`; bắt buộc từ khóa `can_view_speakers`; `fulltext=False`.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Truy vấn rỗng: trả queryset gốc (dòng 99–100).
  - **R2.** Các trường tìm mặc định: mã và tiêu đề (dòng 101).
  - **R3.** `fulltext`: thêm mô tả, tóm tắt, ghi chú, ghi chú nội bộ (dòng 102–108).
  - **R4.** Người xem không được xem diễn giả: tìm theo giá trị đã ẩn danh (dòng 109–110).
  - **R5.** Còn lại: ghép các điều kiện bằng OR và tìm kiếm qua diễn giả, không tìm theo email (dòng 111–115).

---

### #221 `ReviewForm.clean` — `submission/interfaces/forms/review.py:328-345` (CC 5)

- **Mục đích:** Làm sạch điểm review và kiểm tra có đủ điểm bắt buộc.
- **Đầu ra:** `cleaned_data`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Với mỗi hạng mục điểm: lấy điểm `score_<id>`. Điểm không rỗng, không `-`, không `None` thì thêm vào danh sách điểm đã chọn (dòng 332–336).
  - **R2.** Điểm bằng `-` được đổi thành chuỗi rỗng trong dữ liệu đã làm sạch (dòng 337–338).
  - **R3.** Kiểm tra điểm bắt buộc theo danh sách đã chọn. Lỗi thì thêm vào form ở mức không gắn trường (dòng 340–343).

---

### #222 `validate_resource_link_xor_file` — `submission/validators/resource.py:8-14` (CC 5)

- **Mục đích:** Tài nguyên phải có đúng một trong hai: liên kết hoặc file.
- **Ngoại lệ:** `ValidationError` khi cả hai hoặc không có cái nào (dòng 9–14).
- **Quy tắc nghiệp vụ:**
  - **R1.** Có cả liên kết và file: lỗi "Please either provide a link or upload a file, you cannot do both!" (dòng 9–12).
  - **R2.** Không có cả hai: lỗi "Please provide a link or upload a file!" (dòng 13–14).
  - **R3.** Đúng một trong hai: hợp lệ.

---

### #223 `validate_unique_track_name` — `submission/validators/track.py:8-19` (CC 5)

- **Mục đích:** Không cho hai track trong cùng sự kiện có tên trùng nhau.
- **Ngoại lệ:** `ValidationError` gắn với trường `name` khi trùng (dòng 18–19).
- **Quy tắc nghiệp vụ:**
  - **R1.** Track chưa có sự kiện hoặc chưa có tên: thoát, không kiểm tra (dòng 14–15).
  - **R2.** So sánh chuỗi hiển thị của tên với các track khác trong sự kiện, loại chính track này (dòng 16–18).
  - **R3.** Trùng bất kỳ track nào khác: lỗi (dòng 18–19).

---

### #224 `is_agenda_visible` — `agenda/rules.py:39-46` (CC 4)

- **Mục đích:** Quy tắc quyền: lịch công khai có hiển thị hay không.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy sự kiện từ đối tượng (dòng 40).
  - **R2.** Đúng khi có sự kiện, sự kiện công khai, bật cờ `show_schedule`, và có lịch hiện tại (dòng 41–45).

---

### #225 `ScheduleMixin.get_object` — `agenda/views/schedule.py:59-72` (CC 4)

- **Mục đích:** Lấy lịch theo phiên bản trên URL, hoặc lịch hiện tại nếu không có phiên bản hợp lệ.
- **Đầu ra:** `Schedule` hoặc `None`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `version`: tìm lịch có phiên bản khớp không phân biệt hoa thường. Lỗi bất kỳ bị bỏ qua (dòng 61–67).
  - **R2.** Không tìm thấy: dùng lịch hiện tại của sự kiện (dòng 68).
  - **R3.** Có lịch: gắn sự kiện của request vào lịch để tận dụng cache (dòng 69–71).

---

### #249 `MailDetail.form_valid` — `orga/views/mails.py:329-348` (CC 4)

- **Mục đích:** Lưu thư đã sửa, và tùy chọn gửi ngay.
- **Đầu ra:** `redirect`, hoặc kết quả của lớp cha.
- **Tác dụng phụ:** lưu thư; gửi thư khi chọn gửi; đặt thông báo.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gắn sự kiện của request cho thư, rồi lưu bằng lớp cha (dòng 330–331).
  - **R2.** Hành động `send`: lấy lỗi gửi thư. Có lỗi thì báo từng lỗi và chuyển hướng, không gửi (dòng 333–338).
  - **R3.** Không có lỗi: gửi thư và báo thành công (dòng 339–340).
  - **R4.** Hành động khác (`save`): báo đã lưu và nội dung mới sẽ được dùng khi gửi (dòng 341–347).
  - **R5.** Trả kết quả của lớp cha (dòng 348).

---

### #255 `SubmissionCard.draw` — `submission/interfaces/cards.py:107-162` (CC 4)

- **Mục đích:** Vẽ một thẻ PDF cho bài: loại bài (xoay), mã QR tới lịch nhanh, tiêu đề, diễn giả, dòng thông tin, tóm tắt và ghi chú.
- **Tác dụng phụ:** vẽ lên canvas PDF.
- **Quy tắc nghiệp vụ:**
  - **R1.** Vẽ khung chữ nhật toàn thẻ, rồi vẽ tên loại bài theo chiều xoay 90 độ (dòng 108–116).
  - **R2.** Vẽ mã QR dẫn tới URL lịch nhanh của bài, co về kích thước 45 (dòng 118–124).
  - **R3.** Vẽ tiêu đề (tối đa 200 ký tự), rồi tên diễn giả nối bằng dấu phẩy (dòng 126–139).
  - **R4.** Vẽ dòng thông tin: thời lượng (phút), mã bài, ngôn ngữ nội dung, trạng thái (dòng 140–150).
  - **R5.** Có tóm tắt: vẽ tối đa 140 ký tự (dòng 152–157). Có ghi chú: vẽ tối đa 140 ký tự (dòng 159–161).

---

### #256 `_build_datetime` — `submission/interfaces/forms/question.py:193-210` (CC 4)

- **Mục đích:** Dựng trường ngày giờ cho câu hỏi kiểu datetime.
- **Đầu ra:** `DateTimeField`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có giới hạn dưới: thuộc tính `min` của widget là ISO (dòng 195–196). Có giới hạn trên: thuộc tính `max` (dòng 197–198).
  - **R2.** Giá trị khởi tạo: nếu có, chuyển từ ISO sang múi giờ sự kiện. Không có: `None` (dòng 202–206).
  - **R3.** Gắn validator giới hạn dưới và trên khi có giá trị giới hạn (dòng 208–209).

---

### #305 `submission_state_facets` — `submission/domain/queries/submission.py:196-215` (CC 3)

- **Mục đích:** Đếm bài theo trạng thái, và theo trạng thái chờ.
- **Đầu ra:** dict `{trạng_thái: số, "pending_state__<trạng_thái>": số}`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bắt đầu từ mọi bài của sự kiện. Nếu có `usable_states`: lọc theo các trạng thái đó (dòng 203–205).
  - **R2.** Đếm theo `state` (dòng 206).
  - **R3.** Đếm theo `pending_state` trên bài có trạng thái chờ, cùng bộ lọc trạng thái, rồi thêm tiền tố `pending_state__` (dòng 207–213).

---

### #306 `SubmitterAccessCodeForm.__init__` — `submission/interfaces/forms/access_code.py:17-30` (CC 3)

- **Mục đích:** Dựng form mã truy cập người nộp.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `instance` (mã mới): khởi tạo trường `code` bằng mã ngẫu nhiên (dòng 20–21).
  - **R2.** Loại bài chỉ chọn trong sự kiện (dòng 24–26).
  - **R3.** Sự kiện có track đang hoạt động: track chỉ chọn trong sự kiện. Không có: xóa trường `tracks` (dòng 27–30).

---

### #307 `_build_boolean` — `submission/interfaces/forms/question.py:70-78` (CC 3)

- **Mục đích:** Dựng ô đánh dấu cho câu hỏi kiểu đúng/sai.
- **Đầu ra:** `BooleanField`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Câu hỏi bắt buộc: thuộc tính `required` trên ô đánh dấu (dòng 71–73).
  - **R2.** Giá trị khởi tạo: nếu có giá trị ban đầu thì đúng khi chuỗi là `"True"`. Không có thì lấy giá trị mặc định của câu hỏi (dòng 77).

---

### #310 `validate_speakers_within_limit` — `submission/validators/speaker.py:11-35` (CC 3)

- **Mục đích:** Chặn việc thêm diễn giả khi tổng số diễn giả và lời mời chờ vượt giới hạn mỗi bài.
- **Ngoại lệ:** `ValidationError` khi `current + pending + additional` vượt giới hạn (dòng 29–34).
- **Quy tắc nghiệp vụ:**
  - **R1.** Giới hạn lấy từ cấu hình CfP. Không đặt thì dùng `DEFAULT_MAX_SPEAKERS` (dòng 26–28).
  - **R2.** Tổng vượt giới hạn: lỗi có số giới hạn, số diễn giả hiện có, số lời mời chờ (dòng 29–34).
- **Ghi chú:** theo docstring, hàm không gắn vào `Submission.clean()` vì giới hạn chỉ áp cho hành động thêm diễn giả, không áp cho trạng thái lưu của bài.

## Đợt 18 — 18 unit CC 6–7 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #149 `CfPFormMixin._update_cfp_texts` — `cfp/forms.py:77-90` (CC 7)

- **Đã có đặc tả:** cùng hàm với **U-05** trong Đợt 1, cùng dòng mã. Xem đặc tả đầy đủ tại U-05.

---

### #183 `RequestRequire.validate_tag_count` — `cfp/forms.py:218-225` (CC 6)

- **Đã có đặc tả:** cùng hàm với **U-03** trong Đợt 1, cùng dòng mã. Xem đặc tả đầy đủ tại U-03.

---

### #148 `SpeakerView.get_context_data` — `agenda/views/speaker.py:72-98` (CC 7)

- **Mục đích:** Chia câu trả lời công khai của diễn giả thành ba nhóm để hiển thị trên trang diễn giả, và tính các cờ hiển thị thanh bên.
- **Đầu ra:** dict ngữ cảnh.
- **Quy tắc nghiệp vụ:**
  - **R1.** Câu trả lời có kiểu thuộc `short_answers`: nếu câu hỏi bật biểu tượng thì vào nhóm `icon_answers`, không thì vào `short_answers` (dòng 79–83).
  - **R2.** Các kiểu còn lại vào `long_answers` (dòng 84–85).
  - **R3.** Thêm ba danh sách vào ngữ cảnh (dòng 86–88).
  - **R4.** `show_avatar` đúng khi diễn giả có URL ảnh và CfP bật ảnh đại diện (dòng 89–91).
  - **R5.** `show_sidebar` đúng khi có ảnh hiển thị, hoặc có câu trả lời ngắn, hoặc có câu trả lời biểu tượng (dòng 92–94).
  - **R6.** Thêm mã bài mà người dùng đã đăng ký khán giả (dòng 95–97).

---

### #150 `PretalxCeleryExceptionReporter.get_extra_intro` — `common/exceptions.py:89-99` (CC 7)

- **Mục đích:** Thêm tham số tác vụ Celery vào phần mở đầu báo lỗi, để dễ tái hiện lỗi.
- **Đầu ra:** chuỗi (có thể rỗng).
- **Quy tắc nghiệp vụ:**
  - **R1.** Chỉ xử lý khi `celery_args` có đúng hai phần tử: `cargs` và `ckwargs` (dòng 91–92).
  - **R2.** `cargs` có thể lặp được: nối các phần tử bằng dấu phẩy (dòng 93–94).
  - **R3.** `cargs` không rỗng: thêm dòng `Task args:` (dòng 95–96).
  - **R4.** `ckwargs` không rỗng: thêm dòng `Task kwargs:` (dòng 97–98).
- **Trường hợp biên:** `celery_args` không phải bộ hai phần tử: chuỗi rỗng.

---

### #157 `task_cleanup_file` — `common/tasks.py:55-88` (CC 7)

- **Mục đích:** Tác vụ nền: xóa file đã bị thay thế hoặc đã bị xóa khỏi bản ghi.
- **Tác dụng phụ:** xóa file trong kho lưu trữ mặc định; ghi log khi xóa lỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Model không nằm trong danh sách cho phép: thoát (dòng 71–72).
  - **R2.** Tìm bản ghi theo pk. Nếu bản ghi vẫn tồn tại và trường file của nó trỏ tới đúng `path`: thoát, vì file vẫn đang được dùng (dòng 77–81).
  - **R3.** File tại `path` còn tồn tại: xóa khỏi kho lưu trữ. Lỗi `OSError` được ghi log (dòng 83–88).

---

### #158 `datetimerange` — `common/templatetags/datetimerange.py:49-74` (CC 7)

- **Mục đích:** Bộ lọc template: hiển thị khoảng thời gian, gọn hơn khi hai thời điểm cùng ngày.
- **Đầu ra:** HTML an toàn (`format_html`).
- **Quy tắc nghiệp vụ:**
  - **R1.** Cả hai rỗng: chuỗi rỗng (dòng 50–51).
  - **R2.** Chỉ có thời điểm bắt đầu: hiển thị một thời điểm ngắn (dòng 52–53).
  - **R3.** Đổi cả hai sang múi giờ hiện tại (dòng 54–56).
  - **R4.** Cùng ngày: ngày và giờ bắt đầu, nối với giờ kết thúc bằng dấu `–` (dòng 57–64).
  - **R5.** Khác ngày: hiển thị đầy đủ ngày giờ của cả hai, nối bằng ` – ` (dòng 65–68).
  - **R6.** Bọc kết quả trong thẻ `<span class="timerange-block">` (dòng 69–73).

---

### #159 `daterange_es` — `common/text/daterange.py:37-59` (CC 7)

- **Mục đích:** Định dạng khoảng ngày theo tiếng Tây Ban Nha.
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Cùng ngày, tháng, năm: một ngày theo `DATE_FORMAT` (dòng 38–43).
  - **R2.** Cùng tháng và năm: "d - d de Tháng de năm" (dòng 44–50).
  - **R3.** Cùng năm, khác tháng: "d de Tháng - d de Tháng de năm" (dòng 51–58).
  - **R4.** Khác năm: trả chuỗi rỗng (dòng 59).
- **Ghi chú:** R4 trả `""` khi hai ngày khác năm. Đây là hành vi cần xác nhận, vì các hàm daterange khác không có nhánh này theo cùng cách.

---

### #160 `Button.__init__` — `common/ui.py:23-55` (CC 7)

- **Mục đích:** Khởi tạo nút giao diện, với giá trị mặc định lấy từ thuộc tính lớp.
- **Quy tắc nghiệp vụ:**
  - **R1.** `label`, `color`, `size`, `type`: giá trị truyền vào nếu truthy, không thì giá trị mặc định của lớp (dòng 36, 39–40, 43).
  - **R2.** `icon`: nếu truthy, dùng nó. Nếu là `None`, giữ `None`. Nếu là chuỗi rỗng, dùng icon mặc định của lớp (dòng 41).
  - **R3.** `name`, `value`, `extra_classes`, `id` lấy nguyên giá trị truyền vào (dòng 37–38, 42, 44).
  - **R4.** Danh sách `template_context` liệt kê các khóa được đưa vào template (dòng 45–54).

---

### #165 `custom_domain_points_to_site` — `event/validators/event.py:114-146` (CC 7)

- **Mục đích:** Cảnh báo (không chặn) khi tên miền tùy chỉnh không trỏ về trang chính. Hỗ trợ CNAME.
- **Đầu vào:** `value` (URL tên miền); `custom_resolution=None` (kết quả phân giải có thể truyền sẵn).
- **Đầu ra:** `bool`. `True` nghĩa là không có vấn đề để báo.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có giá trị, hoặc không có `SITE_HOST`: `True` (dòng 121–125).
  - **R2.** Chưa có kết quả phân giải: lấy host từ `value` và phân giải. Lỗi `OSError`: `True`, vì tên miền không hợp lệ đã bị từ chối ở bước khác (dòng 126–133).
  - **R3.** Phân giải `SITE_HOST`. Lỗi `OSError`: ghi cảnh báo và trả `True` (dòng 135–145).
  - **R4.** Còn lại: đúng khi tên chuẩn của hai bên giống nhau, hoặc có ít nhất một IP chung (dòng 146).

---

### #166 `ReviewAssignmentForm.__init__` — `orga/forms/review.py:36-70` (CC 7)

- **Mục đích:** Chuẩn bị dữ liệu cho form phân công review: người review, bài, và người review theo track.
- **Đầu vào:** `event`, `review_mapping`, `submissions`, `reviewers` (đều tùy chọn).
- **Tác dụng phụ:** đặt `self.reviewers`, `self.submissions`, `self.reviewers_by_track`, `self.review_mapping`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `review_mapping` rỗng: dùng dict rỗng (dòng 46).
  - **R2.** Người review: dùng `reviewers` truyền vào, không thì người review của sự kiện theo tên. Nạp kèm phân công, nhóm, track của nhóm (dòng 47–51).
  - **R3.** Bài: dùng `submissions` truyền vào, không thì bài của sự kiện theo tiêu đề. Nạp kèm track và người review đã được gán (dòng 52–60).
  - **R4.** Với mỗi nhóm review của sự kiện: nếu nhóm giới hạn track, thêm thành viên vào từng track. Nếu không, thêm vào khóa `None` (dòng 61–69). Khóa `None` đại diện cho mọi track.
  - **R5.** Gọi `__init__` của lớp cha với các tham số còn lại (dòng 70).

---

### #185 `LogMixin.delete` — `common/models/mixins.py:181-192` (CC 6)

- **Mục đích:** Xóa đối tượng và, khi cần, ghi nhật ký xóa cho đối tượng cha.
- **Đầu vào:** `log_kwargs=None`, `skip_log=False`.
- **Tác dụng phụ:** xóa đối tượng; ghi nhật ký `<tiền_tố>.delete` cho cha.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lưu cha trước khi xóa (dòng 182).
  - **R2.** Xóa đối tượng bằng lớp cha (dòng 183).
  - **R3.** Ghi nhật ký khi không có `skip_log`, có cha, cha có `log_action`, và có `log_prefix` (dòng 184–189).
  - **R4.** Ghi nhật ký với `log_kwargs` (hoặc rỗng) (dòng 190–191). Trả kết quả xóa (dòng 192).

---

### #187 `validate_key` — `common/text/css.py:112-130` (CC 6)

- **Mục đích:** Kiểm tra một thuộc tính CSS có được phép không, và với các thuộc tính `background`, `border`, `margin`, `padding` thì kiểm tra từng giá trị.
- **Ngoại lệ:** `ValidationError` khi thuộc tính hoặc giá trị không được phép.
- **Quy tắc nghiệp vụ:**
  - **R1.** Thuộc tính nằm trong danh sách cho phép: thoát (dòng 113–114).
  - **R2.** Tiền tố (phần trước dấu `-`) là một trong bốn thuộc tính trên: với mỗi giá trị cách nhau bằng dấu cách, không thuộc từ khóa cho phép và không khớp mẫu giá trị, ném lỗi "… is not allowed as attribute of …" (dòng 115–124).
  - **R3.** Các thuộc tính khác: ném lỗi "You are not allowed to include … keys in your CSS." (dòng 125–128).

---

### #188 `validate_attendee_signup_settings` — `event/validators/event.py:26-39` (CC 6)

- **Mục đích:** Kiểm tra cấu hình đăng ký khán giả: phải là dict, và danh sách tên miền đăng ký phải hợp lệ.
- **Ngoại lệ:** `ValidationError` với mã tương ứng (`not_dict`, `domains_not_list`), hoặc lỗi từ `validate_domain_name`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Giá trị `None`: hợp lệ (dòng 27–28).
  - **R2.** Không phải dict: lỗi `not_dict` (dòng 29–32).
  - **R3.** `signup_domains` rỗng hoặc vắng mặt được coi là `[]`. Không phải list: lỗi `domains_not_list` (dòng 33–37).
  - **R4.** Kiểm tra từng tên miền bằng `validate_domain_name` (dòng 38–39).

---

### #194 `update_review_phase` — `submission/domain/review.py:94-112` (CC 6)

- **Mục đích:** Chuyển sự kiện sang giai đoạn review đang hiệu lực theo thời gian.
- **Đầu ra:** giai đoạn đang hiệu lực sau khi cập nhật, hoặc `None`.
- **Tác dụng phụ:** tắt giai đoạn hiện tại khi hết hạn; kích hoạt giai đoạn kế tiếp.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có giai đoạn đang hoạt động và còn trong khoảng thời gian: trả giai đoạn đó, không đổi gì (dòng 102–104).
  - **R2.** Có giai đoạn đang hoạt động nhưng đã hết hạn hoặc chưa bắt đầu: tắt giai đoạn đó (dòng 105–106).
  - **R3.** Tìm giai đoạn đầu tiên còn trong khoảng thời gian. Có: kích hoạt và trả về (dòng 107–112).
  - **R4.** Không có giai đoạn nào phù hợp: trả `None` (không có `return` tương ứng).

---

### #195 `QuestionsForm.save` — `submission/interfaces/forms/question.py:361-389` (CC 6)

- **Mục đích:** Lưu toàn bộ câu trả lời đã làm sạch vào đối tượng cha tương ứng với từng câu hỏi.
- **Đầu vào:** `submission`, `speaker`, `review` (tùy chọn, bắt buộc từ khóa); chỉ dùng cho lần gọi này, không đổi `self`.
- **Ngoại lệ:** `ValueError` khi không có đối tượng đích cho một câu hỏi (dòng 379–383).
- **Quy tắc nghiệp vụ:**
  - **R1.** Xác định đối tượng đích cho từng đích câu hỏi: bài, diễn giả, hoặc review. Mỗi đích dùng giá trị truyền vào nếu có, không thì giá trị trong `__init__` (dòng 369–375).
  - **R2.** Với mỗi giá trị đã làm sạch: lấy đối tượng đích theo đích của câu hỏi (dòng 376–378).
  - **R3.** Đối tượng đích là `None`: `ValueError` (dòng 379–383).
  - **R4.** Lưu câu trả lời bằng `save_answer`, gắn kết quả vào trường (dòng 384–388).

---

### #196 `SubmissionInfoForm._configure_submission_types` — `submission/interfaces/forms/submission.py:139-156` (CC 6)

- **Mục đích:** Cấu hình trường loại bài và trường thời lượng của form thông tin bài.
- **Tác dụng phụ:** đổi widget, queryset, trạng thái `disabled` và `help_text` của các trường.
- **Quy tắc nghiệp vụ:**
  - **R1.** CfP yêu cầu thời lượng: ẩn mô tả thời lượng mặc định của loại bài, vì trường thời lượng luôn bắt buộc (dòng 140–142).
  - **R2.** Lấy các loại bài người nộp được chọn, và cờ bị giới hạn bởi mã truy cập (dòng 143–145).
  - **R3.** Loại bài đã bị khóa (`_submission_type_locked`): gán queryset, vô hiệu hóa trường, và thoát (dòng 146–149).
  - **R4.** Còn lại: gắn các lựa chọn cho trường loại bài (dòng 150).
  - **R5.** Có cả trường loại bài và trường thời lượng, mà thời lượng không bắt buộc: thêm gợi ý thời lượng mặc định vào `help_text` (dòng 151–156).

---

### #197 `SubmissionOrgaForm.clean` — `submission/interfaces/forms/submission.py:474-499` (CC 6)

- **Mục đích:** Kiểm tra lịch của bài khi ban tổ chức sửa: khoảng thời gian, phòng và giờ bắt đầu phải đi cùng nhau.
- **Đầu ra:** `data`. Lỗi được gắn vào từng trường.
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra thứ tự giờ bắt đầu và kết thúc bằng `validate_slot_time_range`. Lỗi được gắn vào `end` (dòng 479–482).
  - **R2.** Có phòng nhưng không có giờ bắt đầu: lỗi ở `room` (dòng 483–491).
  - **R3.** Có giờ bắt đầu nhưng không có phòng: lỗi ở `start` (dòng 492–498).

---

### #200 `validate_option_count` — `submission/validators/question.py:31-38` (CC 6)

- **Mục đích:** Kiểm tra số lựa chọn khác nhau của câu hỏi nhiều lựa chọn có nằm trong giới hạn.
- **Ngoại lệ:** `ValidationError` khi vi phạm (dòng 35–38).
- **Quy tắc nghiệp vụ:**
  - **R1.** Đếm số phần tử khác nhau trong `value` (dòng 32). Giá trị rỗng: `0`.
  - **R2.** Vi phạm giới hạn min (khi truthy và lớn hơn số đếm) hoặc max (khi truthy và nhỏ hơn số đếm) (dòng 33).
  - **R3.** Thông điệp = câu hướng dẫn từ `get_option_count_help_text("", min, max)` + " You selected N options." (dòng 34–37).
- **Trường hợp biên:** giá trị trùng lặp chỉ đếm một lần, vì dùng `set`.

## Đợt 19 — 16 unit CC 7–9 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #177 `validate_slot_within_event` — `schedule/validators/slot.py:8-14` (CC 7)

- **Đã có đặc tả:** cùng hàm với **U-06** trong Đợt 1, cùng dòng mã. Xem đặc tả đầy đủ tại U-06.

---

### #114 `generic_event_prefetch` — `common/domain/queries/log.py:14-45` (CC 9)

- **Mục đích:** Dựng `GenericPrefetch` cho nhật ký: với mọi model có khóa liên kết tới sự kiện, bài hoặc câu hỏi, nạp kèm cấu hình CfP và người dùng khi có.
- **Đầu ra:** `GenericPrefetch("content_object", querysets)`.
- **Tác dụng phụ:** nạp trước content type cho các model tìm được.
- **Quy tắc nghiệp vụ:**
  - **R1.** Ba đường đối tượng đủ điều kiện: `event` (kèm `event__cfp`), `submission` (kèm `submission__event__cfp`), `question` (kèm `question__event__cfp`) (dòng 15–19). Người dùng là đường bổ sung (dòng 20).
  - **R2.** Với mỗi model trong ứng dụng: lấy các trường quan hệ và model đích của chúng (dòng 25–29).
  - **R3.** Lấy các đường đủ điều kiện mà model có khóa đích đúng (dòng 30–34). Không có đường nào: bỏ qua model (dòng 35–36).
  - **R4.** Nếu có đường đủ điều kiện, thêm đường người dùng nếu model có khóa người dùng (dòng 37–41). Thêm model và queryset `select_related` các đường này (dòng 42–43).
  - **R5.** Nạp trước content type cho các model đã chọn, rồi trả `GenericPrefetch` (dòng 44–45).

---

### #116 `settings_snapshot` — `common/log.py:152-174` (CC 9)

- **Mục đích:** Chụp trạng thái cài đặt của đối tượng theo các form, để ghi vào nhật ký khi có thay đổi.
- **Đầu vào:** `obj`; `*forms`.
- **Đầu ra:** dict dữ liệu của đối tượng đã bổ sung các khóa cài đặt.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy dữ liệu hiện tại của đối tượng và các cột cài đặt đã tách ra (dòng 153).
  - **R2.** Với mỗi khóa cài đặt dạng `đường_dẫn.tên`: nếu đường dẫn là một cột JSON của đối tượng, ghi `tên` vào tập cột đã tách, và lấy giá trị từ cột hoặc giá trị mặc định của trường (dòng 155–163).
  - **R3.** Nếu đường dẫn không phải cột dữ liệu: đọc thuộc tính trực tiếp và chuyển thành giá trị ghi nhật ký (dòng 164–167).
  - **R4.** Với mỗi cột đã tách, loại các khóa đã tách khỏi cột (dòng 168–173).
  - **R5.** Trả dữ liệu đã cập nhật (dòng 174).

---

### #117 `EventMiddleware._select_locale` — `common/middleware/event.py:269-294` (CC 9)

- **Mục đích:** Chọn ngôn ngữ và múi giờ cho request theo ngữ cảnh sự kiện và người dùng.
- **Tác dụng phụ:** kích hoạt ngôn ngữ và múi giờ; đặt `request.LANGUAGE_CODE` và `request.timezone`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Ngôn ngữ được hỗ trợ: ngôn ngữ của sự kiện nếu có sự kiện, không thì tất cả ngôn ngữ hệ thống (dòng 270–274).
  - **R2.** Ngôn ngữ chọn theo thứ tự ưu tiên: tham số `lang`, tùy chọn người dùng, cookie, trình duyệt, ngôn ngữ sự kiện, và cuối cùng là `LANGUAGE_CODE` (dòng 275–282).
  - **R3.** Kích hoạt ngôn ngữ và đặt `request.LANGUAGE_CODE` theo ngôn ngữ thực tế (dòng 283–284).
  - **R4.** Múi giờ: có sự kiện thì múi giờ sự kiện; người dùng đã đăng nhập thì múi giờ người dùng; còn lại múi giờ mặc định (dòng 287–292).
  - **R5.** Kích hoạt múi giờ và đặt `request.timezone`. Múi giờ không tồn tại (`ZoneInfoNotFoundError`) được bỏ qua và giữ múi giờ trước đó (dòng 286–294).

---

### #118 `RejectInvalidInputMiddleware.process_request` — `common/middleware/security.py:31-52` (CC 9)

- **Mục đích:** Chặn yêu cầu chứa byte null, một kỹ thuật thường dùng trong quét và tấn công.
- **Ngoại lệ:** `BadRequest("Invalid characters in input.")`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đường dẫn chứa `\x00`, hoặc chuỗi truy vấn chứa `\x00` hoặc `%00`: lỗi (dòng 32–37).
  - **R2.** Phương thức POST với kiểu `application/x-www-form-urlencoded`, và có khóa hoặc giá trị nào chứa `\x00`: lỗi (dòng 43–52).
  - **R3.** Multipart không bị kiểm tra, vì dữ liệu nhị phân có thể chứa byte null hợp lệ (dòng 39–42).

---

### #131 `parse_attributes` — `common/components.py:91-113` (CC 8)

- **Mục đích:** Phân tích các thuộc tính `name=value` của thẻ template tùy chỉnh, kiểm tra hợp lệ.
- **Ngoại lệ:** `TemplateSyntaxError` trong ba trường hợp.
- **Đầu ra:** dict `{tên: biểu_thức_đã_biên_dịch}`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Mỗi thuộc tính phải có dạng `tên=giá_trị`, cả tên và giá trị không rỗng (dòng 96–100).
  - **R2.** Tên phải thuộc `props` cho phép. Thông báo liệt kê thuộc tính được chấp nhận và các slot (dòng 101–107).
  - **R3.** Tên không được xuất hiện hai lần (dòng 108–111).
  - **R4.** Giá trị được biên dịch thành bộ lọc template (dòng 112–113).

---

### #132 `get_language_from_query` — `common/middleware/locale.py:22-38` (CC 8)

- **Mục đích:** Lấy ngôn ngữ từ tham số `lang` trên URL, và ghi vào cookie ngôn ngữ.
- **Đầu ra:** mã ngôn ngữ, hoặc `None`.
- **Tác dụng phụ:** đặt cookie ngôn ngữ trên `request.COOKIES` khi có ngôn ngữ hợp lệ.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `lang`: `None` (dòng 23–24).
  - **R2.** `lang` có trong danh sách hỗ trợ (sau khi chuyển chữ thường): giữ nguyên (dòng 25–26).
  - **R3.** Không có trong danh sách: thử `validate_language`. Nếu không hợp lệ, tìm ngôn ngữ hỗ trợ có cùng tiền tố (phần trước dấu `-`) (dòng 27–35).
  - **R4.** Có ngôn ngữ: ghi vào cookie và trả về (dòng 36–38).

---

### #133 `_remap_filter` — `common/receivers.py:65-83` (CC 8)

- **Mục đích:** Đổi giá trị bộ lọc khi sao chép sự kiện: map track, loại bài, tag, câu hỏi và lựa chọn sang bản sao.
- **Đầu ra:** `(tham_số_mới, giá_trị_mới)`. `(None, [])` nếu câu hỏi không còn tồn tại.
- **Quy tắc nghiệp vụ:**
  - **R1.** Giá trị chuyển thành chuỗi (dòng 68).
  - **R2.** `track`, `submission_type`, `tags`: map giá trị theo bảng tương ứng (dòng 69–74).
  - **R3.** Tham số câu hỏi: map khóa câu hỏi. Không map được: `(None, [])` (dòng 75–78).
  - **R4.** Câu hỏi có bản đồ lựa chọn: map giá trị lựa chọn. Không có: giữ giá trị (dòng 79–82).
  - **R5.** Tham số khác: giữ nguyên (dòng 83).

---

### #134 `EventPluginSignal.send` — `common/signals.py:60-89` (CC 8)

- **Mục đích:** Gửi tín hiệu tới các receiver thuộc plugin đang bật cho sự kiện.
- **Đầu ra:** danh sách `(receiver, phản_hồi)`, sắp theo module và tên.
- **Ngoại lệ:** `ValueError` khi `sender` không phải `Event` (dòng 69–70).
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có receiver, hoặc sender đã được đánh dấu không có receiver: trả danh sách rỗng (dòng 73–77).
  - **R2.** Chưa nạp bộ nhớ đệm ứng dụng: nạp (dòng 79–80).
  - **R3.** Với mỗi receiver đang sống và đang hoạt động cho sender: gọi receiver, lưu phản hồi (dòng 82–85).
  - **R4.** Trả danh sách đã sắp xếp theo tên module và tên hàm (dòng 86–88).

---

### #140 `post_create_event` — `event/domain/event.py:54-84` (CC 8)

- **Mục đích:** Xử lý sau khi tạo sự kiện: đặt hạn CfP, lưu thiết lập hiển thị, xử lý logo, và đảm bảo người tạo có quyền.
- **Tác dụng phụ:** lưu CfP, sự kiện; tạo nhóm và gán thành viên nếu cần.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có `deadline`: gắn múi giờ sự kiện và lưu CfP (dòng 55–57).
  - **R2.** Có thiết lập hiển thị: chỉ ghi các khóa có giá trị truthy, và lưu nếu có thay đổi (dòng 59–66).
  - **R3.** Có logo: xử lý ảnh logo (dòng 68–69).
  - **R4.** Người dùng đã có nhóm của tổ chức, với toàn bộ sự kiện và quyền sửa thiết lập và bài: không cần làm gì thêm (dòng 71–77).
  - **R5.** Không có quyền đó: tạo nhóm mới cho tổ chức với hai quyền, thêm người dùng, và giới hạn nhóm vào sự kiện này (dòng 78–84).

---

### #141 `EventWizardPluginForm.__init__` — `event/interfaces/forms/event.py:701-735` (CC 8)

- **Mục đích:** Dựng trường chọn plugin cho bước plugin của trình tạo sự kiện.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy plugin theo nhóm, và tạo các lựa chọn theo nhóm (dòng 713–720).
  - **R2.** Không có plugin nào: thoát, không thêm trường (dòng 721–722).
  - **R3.** Có sự kiện sao chép: giá trị khởi tạo là các plugin của sự kiện đó mà vẫn còn có sẵn (dòng 723–728).
  - **R4.** Thêm trường `plugins` với lựa chọn, giá trị khởi tạo và widget theo plugin (dòng 729–734).

---

### #147 `get_option_count_help_text` — `submission/validators/question.py:11-28` (CC 8)

- **Mục đích:** Câu hướng dẫn số lựa chọn cho câu hỏi nhiều lựa chọn. Cùng cấu trúc với `get_tag_help_text` (U-04).
- **Đầu ra:** chuỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có min và max: trả `text` (dòng 12–13).
  - **R2.** `text` truthy thì thêm dấu cách (dòng 14).
  - **R3.** Cả hai đặt: bằng nhau thì "exactly N options", khác thì "between min and max options" (dòng 15–23).
  - **R4.** Chỉ min: "at least N options" (dòng 24–25). Còn lại (chỉ max): "at most N options" (dòng 26–27).
  - **R5.** Trả chuỗi đã ghép và strip (dòng 28).

---

### #167 `AddSpeakerForm.__init__` — `orga/forms/submission.py:96-133` (CC 7)

- **Mục đích:** Dựng form thêm diễn giả: ô tìm kiếm, ngôn ngữ, và nội dung thư mời mặc định.
- **Tác dụng phụ:** đặt `created_profile=False`, `event`, `submission`, `standalone`; đổi widget và trường.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gắn URL tìm diễn giả cho ô chọn diễn giả (dòng 110).
  - **R2.** Chế độ độc lập: ô chọn không cho chọn diễn giả đã có, thêm ghi chú "This speaker already exists.", và đánh dấu gửi lời mời (dòng 111–116).
  - **R3.** Sự kiện có ít hơn hai ngôn ngữ đặt tên: xóa trường ngôn ngữ. Không thì đặt lựa chọn và giá trị mặc định là ngôn ngữ sự kiện (dòng 117–121).
  - **R4.** Vai trò mẫu thư: lời mời diễn giả độc lập nếu là chế độ độc lập, không thì lời mời diễn giả mới (dòng 122–127).
  - **R5.** Form chưa gắn dữ liệu: điền tiêu đề và nội dung thư mời theo biến thể đã lưu cho ngôn ngữ sự kiện, không có thì render mặc định (dòng 128–133).

---

### #168 `AddSpeakerForm._resolve_speaker` — `orga/forms/submission.py:241-257` (CC 7)

- **Mục đích:** Xác định hồ sơ diễn giả cho bước thêm diễn giả: dùng hồ sơ đã chọn, hoặc hồ sơ có cùng email, hoặc tạo mới.
- **Đầu ra:** `SpeakerProfile`.
- **Tác dụng phụ:** đặt `created_profile=True` khi tạo hồ sơ mới.
- **Quy tắc nghiệp vụ:**
  - **R1.** Trường `speaker` đã là hồ sơ: trả hồ sơ đó (dòng 243–245).
  - **R2.** Có email và đã có hồ sơ cùng email trong sự kiện: trả hồ sơ đó (dòng 246–249).
  - **R3.** Còn lại: đánh dấu đã tạo hồ sơ và tạo mới với tên, email, ngôn ngữ, người thực hiện (dòng 250–256).

---

### #170 `EventLive.post` — `orga/views/event.py:229-253` (CC 7)

- **Mục đích:** Công khai hoặc ẩn sự kiện theo hành động gửi lên.
- **Đầu ra:** `redirect` về trang cơ sở của sự kiện.
- **Tác dụng phụ:** kích hoạt hoặc tắt sự kiện; đặt thông báo.
- **Quy tắc nghiệp vụ:**
  - **R1.** Hành động `activate`, sự kiện đã công khai: báo "already live" (dòng 233–234).
  - **R2.** Hành động `activate`, sự kiện chưa công khai: kích hoạt. Có lỗi thì báo từng lỗi (dòng 236–243). Thành công: báo "now public", và các thông báo bổ sung (dòng 244–247).
  - **R3.** Không phải `activate` và sự kiện đã ẩn: báo "already hidden" (dòng 248–249).
  - **R4.** Còn lại: ẩn sự kiện và báo "now hidden" (dòng 250–252).

---

### #178 `InfoForm.clean_additional_speaker` — `submission/interfaces/forms/submission.py:284-308` (CC 7)

- **Mục đích:** Kiểm tra số diễn giả bổ sung (theo email) không vượt giới hạn của bài.
- **Đầu ra:** danh sách email.
- **Ngoại lệ:** `ValidationError` từ `validate_speakers_within_limit`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có email: trả danh sách rỗng (dòng 286–287).
  - **R2.** Bài đã lưu: chỉ đếm email chưa được mời (so sánh không phân biệt hoa thường). Lấy số diễn giả hiện có và số lời mời chờ (dòng 288–298).
  - **R3.** Bài chưa lưu: mọi email là mới. Người nộp là diễn giả đầu tiên, nên số hiện có là 1, số chờ là 0 (dòng 299–303).
  - **R4.** Có email mới: kiểm tra giới hạn (dòng 304–307). Trả danh sách email (dòng 308).

---

## Đợt 20 — 12 unit CC 9–10 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #101 `get_line_parts` — `agenda/views/ascii.py:111-124` (CC 10)

- **Mục đích:** Chọn ký tự vẽ cho một đoạn trong lịch ASCII, dựa trên các cờ nối và điểm đầu cuối.
- **Đầu vào:** `start1`, `start2`, `end1`, `end2`, `run1`, `run2`, `fill_char`.
- **Đầu ra:** danh sách một phần tử gồm ký tự vẽ.
- **Quy tắc nghiệp vụ:**
  - **R1.** `run1` đúng và (`start2` hoặc `end2`): ký tự `├` (dòng 114–115).
  - **R2.** `run2` đúng và (`start1` hoặc `end1`): ký tự `┤` (dòng 116–117).
  - **R3.** Có điểm đầu hoặc cuối nào: ký tự phân cách tính theo các điểm đó (dòng 118–119).
  - **R4.** `run1` hoặc `run2` đúng: ký tự `UD` (dòng 120–121).
  - **R5.** Còn lại: `fill_char` (dòng 122–123).

---

### #102 `ScheduleView.get` — `agenda/views/schedule.py:143-172` (CC 10)

- **Mục đích:** Chọn định dạng trả về lịch theo header `Accept`.
- **Đầu ra:** `HttpResponse` từ HTML, văn bản, hoặc chuyển hướng 303 tới xuất Frab.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chế độ xuất HTML (cờ `is_html_export`, chỉ đặt bởi lệnh quản lý): dùng HTML (dòng 146–148).
  - **R2.** Không có `Accept` hoặc chỉ là `*/*`: trả văn bản (dòng 150–152).
  - **R3.** Chấp nhận `text/html`: trả HTML (dòng 155–156).
  - **R4.** Chấp nhận `text/plain`: trả văn bản (dòng 158–159).
  - **R5.** Chấp nhận `application/xml` hoặc `text/xml` (Frab XML), hoặc `application/json` (Frab JSON): chuyển hướng 303 tới URL xuất tương ứng (dòng 161–170).
  - **R6.** Còn lại: trả HTML (dòng 172).
- **Ghi chú:** thứ tự kiểm tra có ý nghĩa. `text/html` được kiểm tra trước `text/plain`, và cả hai trước các định dạng xuất.

---

### #103 `get_font_definitions` — `common/fonts.py:23-60` (CC 10)

- **Mục đích:** Sinh các quy tắc `@font-face` CSS cho các họ font được chọn.
- **Đầu vào:** `fonts` (dict tất cả font), `selected_fonts` (tên họ font).
- **Đầu ra:** chuỗi CSS, các quy tắc cách nhau bằng dấu xuống dòng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bỏ qua họ font không có trong `fonts` (dòng 34–35).
  - **R2.** Bỏ qua biến thể không phải dict, hoặc không có định dạng nguồn nào (dòng 38–46).
  - **R3.** Nguồn: với mỗi định dạng theo thứ tự `woff2`, `woff`, `truetype` có trong biến thể, tạo `url(...) format(...)` qua `static` (dòng 40–44).
  - **R4.** Kiểu chữ: biến thể `italic` hoặc `bolditalic` là nghiêng, còn lại là thường (dòng 49–52).
  - **R5.** Độ đậm: biến thể `bold` hoặc `bolditalic` là đậm, còn lại là thường (dòng 53–56).
  - **R6.** Ghi thêm `src` và `font-display: swap`, rồi đóng khối (dòng 57–59).

---

### #104 `Command.handle` (lệnh `init`) — `common/management/commands/init.py:56-128` (CC 10)

- **Mục đích:** Lệnh khởi tạo một lần: tạo quản trị viên, tạo tổ chức đầu tiên kèm nhóm, rồi in các bước tiếp theo.
- **Tác dụng phụ:** tạo người dùng quản trị, tổ chức, và nhóm; ghi ra màn hình.
- **Ngoại lệ:** `sys.exit(-1)` khi thiếu biến môi trường ở chế độ không tương tác, hoặc khi tạo tổ chức lỗi ở chế độ không tương tác.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chế độ không tương tác: kiểm tra các biến môi trường bắt buộc. Thiếu một biến thì báo lỗi và thoát (dòng 68–83).
  - **R2.** Tạo người dùng quản trị qua `createsuperuser`, rồi lấy người quản trị mới nhất (dòng 88–90).
  - **R3.** Nhập tên tổ chức (dòng 97–100). Vòng lặp nhập slug: tạo tổ chức và nhóm. Lỗi `ValidationError`: in từng thông báo. Không tương tác thì thoát; tương tác thì hỏi lại (dòng 101–116).
  - **R4.** In URL tạo sự kiện và URL nhóm tổ chức (dòng 118–128).
- **Ghi chú:** tuple biến môi trường bắt buộc ở dòng 68–73 liệt kê `DJANGO_SUPERUSER_EMAIL` hai lần (dòng 69 và 70). Điều này không gây lỗi, nhưng là dư thừa cần xem lại.

---

### #105 `EventPluginSignal._is_active` (staticmethod) — `common/signals.py:40-58` (CC 10)

- **Mục đích:** Quyết định một receiver có được chạy cho sự kiện hay không: receiver của lõi luôn chạy, receiver của plugin chỉ chạy khi plugin được bật.
- **Đầu ra:** `bool`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Module của receiver thuộc `CORE_MODULES`: `True` (dòng 42–46).
  - **R2.** Sự kiện không có plugin nào: `False` (dòng 48–49).
  - **R3.** Có sự kiện: đi lên từng cấp trong đường dẫn module đến khi tìm thấy ứng dụng đã đăng ký (dòng 50–56).
  - **R4.** Trả `True` khi tìm thấy ứng dụng và tên ứng dụng nằm trong `plugin_list` của sự kiện (dòng 57).
  - **R5.** Không có sự kiện: `False` (dòng 58).

---

### #106 `EventForm.__init__` — `event/interfaces/forms/event.py:191-248` (CC 10)

- **Mục đích:** Dựng form sự kiện: gợi ý tên miền, ngôn ngữ, trang nổi bật, quyền sửa slug, và lựa chọn phông chữ.
- **Tác dụng phụ:** sửa `help_text`, `choices`, `widget`, `initial`, `disabled`; xóa một số trường.
- **Quy tắc nghiệp vụ:**
  - **R1.** Thêm hướng dẫn CNAME vào `help_text` của tên miền tùy chỉnh (dòng 194–197).
  - **R2.** Đặt giá trị khởi tạo cho ngôn ngữ và ngôn ngữ nội dung (dòng 198–199).
  - **R3.** Thêm liên kết trang nổi bật vào `help_text` của `show_featured` (dòng 200–206). Chế độ `show_featured` là `never`: xóa trường `featured_sessions_text` (dòng 207–208).
  - **R4.** Có tên miền tùy chỉnh: đặt tiền tố hiển thị của slug là tên miền (dòng 209–210).
  - **R5.** Không phải quản trị viên: vô hiệu hóa slug và đổi gợi ý (dòng 211–215).
  - **R6.** Đặt lại gợi ý cho ngày kết thúc (dòng 216–218).
  - **R7.** Lựa chọn ngôn ngữ: chỉ các ngôn ngữ hiển thị được, hoặc đã được plugin bật (dòng 219–224). Lựa chọn ngôn ngữ nội dung theo ngôn ngữ có sẵn (dòng 225).
  - **R8.** Có phông chữ: lựa chọn tiêu đề và văn bản, mỗi nhóm có mục mặc định và widget chọn phông (dòng 227–243). Không có phông: xóa hai trường phông (dòng 244–246).
  - **R9.** Gọi `_init_attendee_signup_fields` (dòng 248).

---

### #107 `PreferencesView.post` — `orga/views/person.py:185-235` (CC 10)

- **Mục đích:** Lưu cột hiển thị và thứ tự sắp xếp của một bảng cho người dùng hiện tại, qua JSON.
- **Đầu ra:** `JsonResponse`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đọc JSON. Không có `table_name`: 400 "table_name is required" (dòng 187–192).
  - **R2.** Lấy tùy chọn của người dùng cho sự kiện (dòng 194).
  - **R3.** `reset`: xóa cột và thứ tự, ghi lại thay đổi (dòng 196–198).
  - **R4.** Không reset: `columns` không phải `None` thì phải là danh sách (400 nếu không), rồi đặt (dòng 200–210).
  - **R5.** `ordering` không phải `None` thì phải là danh sách (400 nếu không). Danh sách rỗng: xóa thứ tự; không rỗng: đặt thứ tự (dòng 212–222).
  - **R6.** Lưu tùy chọn (dòng 224). Trả `{"success": True}` (dòng 226).
  - **R7.** Lỗi JSON không hợp lệ: 400 "Invalid JSON" (dòng 228–229).
  - **R8.** Lỗi `ValueError`, `KeyError`, `AttributeError`: 500 với thông điệp lỗi. Nhánh này được đánh dấu là phòng thủ (dòng 230–235).

---

### #119 `form_errors` (template tag) — `common/templatetags/form_errors.py:28-52` (CC 9)

- **Mục đích:** Tạo một bản tóm tắt lỗi cho nhiều form, không hiển thị lỗi hai lần.
- **Đầu ra:** dict `{"errors": [...], "field_errors": [...]}`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Làm phẳng các form đầu vào, bỏ form đã hiển thị tóm tắt (dòng 33–37).
  - **R2.** Với mỗi form: đánh dấu đã hiển thị. Nếu có `non_form_errors` (formset): lấy lỗi formset rồi bỏ qua phần còn lại (dòng 39–43).
  - **R3.** Còn lại: lấy lỗi không gắn trường, và lỗi của các trường ẩn (dòng 44–46).
  - **R4.** Nếu `fields` đúng: lấy danh sách trường có lỗi từ mọi form. Không thì rỗng (dòng 47–51).

---

### #120 `Event.clean` — `event/models/event.py:465-481` (CC 9)

- **Mục đích:** Kiểm tra sự kiện khi lưu từ admin: slug duy nhất, thứ tự ngày, và ngôn ngữ mặc định nằm trong danh sách ngôn ngữ.
- **Ngoại lệ:** `ValidationError` với dict lỗi theo trường (`date_from`, `locale`), hoặc lỗi từ `validate_event_slug_unique`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chuyển slug thành chữ thường (dòng 467–468).
  - **R2.** Kiểm tra slug duy nhất, loại trừ chính sự kiện khi đã lưu (dòng 469–471).
  - **R3.** Ngày bắt đầu sau ngày kết thúc: lỗi ở `date_from` (dòng 472–473).
  - **R4.** Ngôn ngữ mặc định không có trong danh sách ngôn ngữ đang bật: lỗi ở `locale` (dòng 474–478).

---

### #123 `QuestionAnswerFilter.filter` — `submission/interfaces/filters.py:120-136` (CC 9)

- **Mục đích:** Lọc bài theo câu trả lời câu hỏi: theo lựa chọn cụ thể, đã trả lời, hoặc chưa trả lời.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tách giá trị đặc biệt `ANSWERED` và `UNANSWERED` khỏi giá trị cụ thể (dòng 121–122).
  - **R2.** Có giá trị cụ thể: nếu câu hỏi có lựa chọn, khớp theo lựa chọn. Không thì khớp theo nội dung câu trả lời. Thêm các khóa bài tương ứng vào điều kiện (dòng 125–130).
  - **R3.** Có `ANSWERED`: bài có lựa chọn hoặc có câu trả lời không rỗng (dòng 131–133).
  - **R4.** Có `UNANSWERED`: bài không nằm trong tập có câu trả lời (dòng 134–135).
  - **R5.** Lọc theo điều kiện đã ghép bằng OR (dòng 136).

---

### #124 `QuestionOrgaForm._get_pending_option_count` — `submission/interfaces/forms/question.py:484-496` (CC 9)

- **Mục đích:** Tính số lựa chọn sẽ có sau khi lưu, để kiểm tra giới hạn trước khi lưu.
- **Đầu ra:** số nguyên.
- **Quy tắc nghiệp vụ:**
  - **R1.** Số lựa chọn hiện có: đếm nếu câu hỏi đã có khóa chính, không thì 0 (dòng 485).
  - **R2.** Có lựa chọn tải lên: thay thế thì bằng số tải lên; không thì cộng thêm (dòng 486–489).
  - **R3.** Formset lựa chọn không có hoặc không hợp lệ: trả số hiện có (dòng 490–491).
  - **R4.** Còn lại: đếm các dòng formset có nội dung và không bị đánh dấu xóa (dòng 492–495).

---

### #125 `ReviewScoreCategoryForm.save` — `submission/interfaces/forms/review.py:221-239` (CC 9)

- **Mục đích:** Lưu hạng mục điểm review, kèm cập nhật, xóa, và tạo mới các nhãn điểm.
- **Đầu ra:** hạng mục đã lưu.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lưu hạng mục bằng lớp cha (dòng 222).
  - **R2.** Với mỗi nhãn điểm hiện có: nếu có trường thay đổi liên quan đến điểm đó: giá trị rỗng thì xóa điểm, không thì cập nhật giá trị và nhãn (dòng 223–233).
  - **R3.** Với mỗi nhãn điểm mới: tạo điểm nếu có giá trị và có nhãn (dòng 234–238).
  - **R4.** Trả hạng mục (dòng 239).

## Đợt 21 — 8 unit CC 8–11 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #85 `widget_data` — `agenda/views/widget.py:85-127` (CC 11)

- **Mục đích:** Trả dữ liệu JSON cho widget lịch công khai, có kiểm tra quyền, phiên bản lịch, và tiêu đề CORS.
- **Đầu vào:** `request`, `event`; `version=None` (hoặc `?v=` trên URL).
- **Đầu ra:** `JsonResponse`, hoặc `Http404`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Yêu cầu `OPTIONS`: trả JSON rỗng với CORS, không kiểm tra thêm (dòng 102–106).
  - **R2.** Không có quyền `schedule.view_widget_schedule`: 404 (dòng 107–108).
  - **R3.** Phiên bản là `wip`: cần quyền `schedule.orga_view_schedule`, không có thì 404. Lấy lịch WIP (dòng 112–115).
  - **R4.** Phiên bản khác: tìm lịch có phiên bản khớp không phân biệt hoa thường (dòng 116–117).
  - **R5.** Không tìm thấy: dùng lịch hiện tại. Không có lịch hiện tại: 404 (dòng 119–121).
  - **R6.** Dựng dữ liệu bằng `build_widget_data`, với `all_talks` khi lịch chưa có phiên bản. Trả JSON kèm tiêu đề CORS (dòng 123–127).

---

### #87 `check_system_email` — `common/checks.py:119-158` (CC 11)

- **Mục đích:** Kiểm tra hệ thống Django: cấu hình email hệ thống có đầy đủ và hợp lệ không.
- **Đầu ra:** danh sách `CheckMessage`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra theo ứng dụng có giá trị: không báo gì (dòng 120–121).
  - **R2.** Các trường `mail.host`, `mail.port` (nếu có cấu hình SMTP) và `mail.from` thiếu giá trị: cảnh báo W003 liệt kê các trường thiếu (dòng 123–139).
  - **R3.** Bật cả TLS và SSL: lỗi E002 (dòng 140–148).
  - **R4.** `MAIL_FROM` có giá trị nhưng không có `@` trong địa chỉ đã tách: lỗi E003 (dòng 149–157).
  - **R5.** Trả danh sách thông báo (dòng 158).

---

### #88 `Command.build_cfp_stage` — `common/management/commands/create_test_event.py:168-229` (CC 11)

- **Mục đích:** Sinh dữ liệu thử nghiệm cho giai đoạn CfP: số bài ngẫu nhiên trong khoảng mục tiêu, phân bố theo thời gian, và một số diễn giả nộp nhiều bài.
- **Tác dụng phụ:** tạo diễn giả, bài, và liên kết diễn giả với bài.
- **Quy tắc nghiệp vụ:**
  - **R1.** Số bài buổi nói ngẫu nhiên trong khoảng 40–65, số workshop trong khoảng 13–20 (dòng 175–177).
  - **R2.** Số diễn giả trong khoảng từ tổng/1.8 đến tổng/1.1 (dòng 178–180). Tạo diễn giả, rồi thêm các diễn giả ngẫu nhiên để đủ số bài (dòng 181–183).
  - **R3.** Mốc thời gian nộp, lùi từ hạn CfP hoặc thời điểm hiện tại: khoảng 10% bài trong 7–20 ngày trước; khoảng 5% trong 3–7 ngày trước; khoảng 5% trong 1–3 ngày trước; phần còn lại trong ngày cuối (dòng 185–213).
  - **R4.** Gán loại bài: workshop và talk theo số đã chọn, xáo trộn (dòng 214–219).
  - **R5.** Tạo bài theo cặp diễn giả, loại bài, thời điểm (dòng 220–225).
  - **R6.** Thêm 5–15 liên kết ngẫu nhiên giữa bài và diễn giả, để có bài nhiều diễn giả và diễn giả nộp nhiều bài (dòng 226–229).
- **Ghi chú:** `zip(..., strict=False)` ở dòng 223 bỏ qua phần thừa nếu các danh sách khác độ dài. Với logic hiện tại các danh sách bằng nhau, nên không ảnh hưởng.

---

### #89 `EventMiddleware._handle_domain` — `common/middleware/event.py:186-228` (CC 11)

- **Mục đích:** Xử lý tên miền của request: sự kiện trên tên miền tùy chỉnh, chuyển hướng các trang không thuộc sự kiện, hoặc từ chối tên miền lạ.
- **Ngoại lệ:** `DisallowedHost` khi tên miền không biết (dòng 228).
- **Quy tắc nghiệp vụ:**
  - **R1.** URL thuộc danh sách cho phép mọi tên miền, hoặc đường dẫn `/api/`: bỏ qua (dòng 187–188).
  - **R2.** Xác định `uses_custom_domain`: không phải tên miền mặc định, không ở DEBUG, và không phải host cục bộ (dòng 190–199).
  - **R3.** Có sự kiện trong request: chuyển cho `_handle_event_domain` (dòng 201–202).
  - **R4.** Không dùng tên miền tùy chỉnh: bỏ qua (dòng 204–206).
  - **R5.** Trang tổ chức (`/orga`) trên tên miền tùy chỉnh: chuyển về tên miền chính (dòng 208–210).
  - **R6.** Có sự kiện trên tên miền tùy chỉnh: lưu danh sách vào request. Nếu có sự kiện công khai, chuyển tới sự kiện đó. Không có sự kiện công khai: trả `None` để hiển thị trang bắt đầu (dòng 212–223).
  - **R7.** Còn lại: tên miền không biết, ném `DisallowedHost` (dòng 225–228).

---

### #108 `questions_for_user` — `submission/domain/queries/question.py:53-90` (CC 10)

- **Mục đích:** Trả các câu hỏi người dùng được xem, có lọc theo quyền reviewer và theo nhóm được giới hạn.
- **Đầu ra:** queryset.
- **Quy tắc nghiệp vụ:**
  - **R1.** Reviewer bị giới hạn (không có quyền sửa bài, và là reviewer) và được xem tên diễn giả: câu hỏi hiển thị cho reviewer hoặc có đích là reviewer, đang hoạt động (dòng 65–69).
  - **R2.** Reviewer bị giới hạn không được xem tên diễn giả (giai đoạn ẩn danh): chỉ câu hỏi công khai (dòng 70–72).
  - **R3.** Có quyền `update_question`: mọi câu hỏi (dòng 73–75).
  - **R4.** Có quyền `orga_list_question`: mọi câu hỏi (dòng 76–79).
  - **R5.** Có quyền `list_question`: chỉ câu hỏi công khai (dòng 80–82).
  - **R6.** Không quyền nào: rỗng (dòng 83–84).
  - **R7.** Lọc tiếp theo nhóm: người vô danh chỉ thấy câu hỏi không giới hạn nhóm. Người đăng nhập thấy câu hỏi không giới hạn nhóm hoặc thuộc nhóm của mình (dòng 86–90).

---

### #109 `_resolve_fonts` — `submission/interfaces/cards.py:165-201` (CC 10)

- **Mục đích:** Chọn tên font reportlab cho tiêu đề và văn bản của thẻ bài, theo cài đặt sự kiện, có dự phòng về font mặc định.
- **Đầu ra:** bộ ba `(font_tiêu_đề, font_văn_bản, font_nghiêng_văn_bản)`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có sự kiện: trả font mặc định `Titillium-Bold`, `Muli`, `Muli-Italic` (dòng 172–177).
  - **R2.** Font tiêu đề được chọn và có trong danh sách font: đăng ký font. Nếu có kiểu thường thì dùng tên font; nếu có kiểu đậm thì dùng `<tên>-Bold` (dòng 179–190).
  - **R3.** Font văn bản được chọn và có trong danh sách font: đăng ký font. Nếu có kiểu thường thì dùng tên font; font nghiêng là `<tên>-Italic` nếu có kiểu nghiêng, không thì dùng chính tên font (dòng 192–199).
  - **R4.** Không đủ điều kiện ở R2 và R3: giữ font mặc định tương ứng (dòng 183–199).

---

### #110 `QuestionOrgaForm.clean_options` — `submission/interfaces/forms/question.py:463-482` (CC 10)

- **Mục đích:** Đọc tệp lựa chọn tải lên, chấp nhận JSON (danh sách đối tượng i18n) hoặc văn bản thường (mỗi dòng một lựa chọn).
- **Đầu ra:** danh sách `LazyI18nString`, hoặc danh sách chuỗi, hoặc `None` khi không có tệp.
- **Ngoại lệ:** `ValidationError` "Could not read file." khi không đọc được hoặc không phải UTF-8 (dòng 469–471).
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có tệp: `None` (dòng 466–467).
  - **R2.** Đọc nội dung UTF-8 (dòng 468–471).
  - **R3.** Phân tích JSON. Nếu là danh sách các đối tượng: trả danh sách `LazyI18nString` (dòng 473–479).
  - **R4.** JSON không phải danh sách, hoặc danh sách có phần tử không phải đối tượng, hoặc không phải JSON: rơi vào nhánh dự phòng (dòng 480–482).
  - **R5.** Nhánh dự phòng: tách nội dung theo dòng, bỏ khoảng trắng và dòng rỗng (dòng 481–482).
- **Ghi chú:** các lệnh `raise TypeError` ở dòng 476 và 478 được dùng như luồng điều khiển nội bộ, và đã có chú thích noqa tương ứng.

---

### #111 `SubmissionInfoForm._prefill_initial` — `submission/interfaces/forms/submission.py:78-94` (CC 10)

- **Mục đích:** Điền giá trị mặc định cho loại bài, track, và ngôn ngữ nội dung của bài mới hoặc bài thiếu thông tin. Thay đổi trực tiếp `initial`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có bài, hoặc bài chưa có loại bài: chọn loại bài theo thứ tự ưu tiên: loại bài đầu tiên của mã truy cập, giá trị khởi tạo có sẵn, loại bài mặc định của CfP (dòng 82–90).
  - **R2.** Bài mới có mã truy cập: track là track đầu tiên của mã (dòng 91–92).
  - **R3.** Bài chưa có ngôn ngữ nội dung: dùng ngôn ngữ của sự kiện (dòng 93–94).

---

### Ghi chú chung của đợt

- Trong đợt này có hai hàm dùng luồng điều khiển bằng ngoại lệ (`clean_options`) và một hàm có chú thích "đánh dấu phòng thủ" (`PreferencesView.post` ở đợt 20). Cả hai đều được ghi lại trong đặc tả tương ứng.
- Các hàm thuộc `create_test_event` chỉ dùng để sinh dữ liệu thử, không phải logic nghiệp vụ.

## Đợt 22 — 4 unit CC 11–12 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #72 `SessionMiddleware.process_response` — `common/middleware/domains.py:29-69` (CC 12)

- **Mục đích:** Ghi cookie phiên sau khi xử lý request: xóa cookie khi phiên rỗng, hoặc lưu phiên và gửi lại cookie khi phiên đã đổi.
- **Đầu vào:** `request`, `response`.
- **Đầu ra:** `response` đã chỉnh sửa.
- **Tác dụng phụ:** có thể xóa cookie, thêm header `Vary`, lưu phiên, đặt cookie.
- **Quy tắc nghiệp vụ:**
  - **R1.** Đọc các thuộc tính phiên `accessed`, `modified`, `empty`. Thiếu thuộc tính (không phải phiên): trả response không đổi (dòng 30–35).
  - **R2.** Cookie phiên có trong request và phiên rỗng: xóa cookie và trả ngay (dòng 39–41).
  - **R3.** Phiên đã truy cập: thêm `Vary: Cookie` (dòng 42–43).
  - **R4.** Phiên đã đổi, hoặc cấu hình lưu mỗi request: tính `max_age` và `expires`. Phiên không hết hạn khi đóng trình duyệt thì để `None` (dòng 44–50).
  - **R5.** Status khác 500: lưu phiên. Nếu lưu lỗi `UpdateError` thì tạo phiên mới (dòng 53–57). Status 500 không lưu phiên (dòng 52–53).
  - **R6.** Đặt cookie phiên với các tham số: `max_age`, `expires`, domain, path, `secure` theo scheme, `httponly`, `samesite` (dòng 58–68).
  - **R7.** Trả response (dòng 69).

---

### #73 `LogMixin.get_instance_data` — `common/models/mixins.py:128-169` (CC 12)

- **Mục đích:** Lấy giá trị các trường của đối tượng để so sánh khi ghi nhật ký thay đổi. Bỏ qua trường tự cập nhật, trường nhạy cảm, và trường nhị phân.
- **Đầu ra:** dict `{tên_trường: giá_trị_đã_chuẩn_hóa}`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bỏ các trường trong `excluded_fields` (`created`, `updated`, `is_active`, `last_login`, `user`, `event`, `code`), các trường nhạy cảm, trường có `thumbnail` trong tên, và trường `auto_now` hoặc `auto_now_add` (dòng 146–154).
  - **R2.** Khóa ngoại: lưu giá trị khóa (attname) (dòng 156–158).
  - **R3.** `FileField`: lưu tên file, hoặc `None` (dòng 163–164).
  - **R4.** `UUIDField`: lưu chuỗi UUID, hoặc `None` (dòng 165–166).
  - **R5.** Còn lại: chuẩn hóa bằng `serialize_log_value` (dòng 167–168).
  - **R6.** Trả dict (dòng 169).
- **Ghi chú:** theo docstring, hàm không xử lý quan hệ nhiều-nhiều.

---

### #75 `log_initial` — `common/text/console.py:91-136` (CC 12)

- **Mục đích:** In khối thông tin khởi động của pretalx ra terminal: phiên bản, file cấu hình, cơ sở dữ liệu, log, Python, mã nguồn, plugin, và cảnh báo chế độ phát triển.
- **Đầu ra:** không (in ra màn hình).
- **Quy tắc nghiệp vụ:**
  - **R1.** Chạy với quyền root (`geteuid() == 0`): in cảnh báo đậm. Lỗi khi không có `geteuid` (không phải Unix) bị bỏ qua (dòng 92–94).
  - **R2.** Không có `CONFIG_FILES`: thoát, không in (dòng 96–98). Cấu hình thử nghiệm không in gì.
  - **R3.** Lấy tên cơ sở dữ liệu và backend từ phần sau dấu chấm của `ENGINE` (dòng 100–101).
  - **R4.** Dựng sáu dòng cơ bản: phiên bản (đậm), cấu hình, cơ sở dữ liệu, log, Python, mã nguồn (dòng 103–110).
  - **R5.** Có plugin: ngắt dòng danh sách plugin theo độ rộng 92. Dòng đầu có nhãn, các dòng sau thụt lề 11 khoảng trắng (dòng 111–114).
  - **R6.** Chế độ DEBUG: thêm dòng cảnh báo đậm "DEVELOPMENT MODE, DO NOT USE IN PRODUCTION!" (dòng 115–116).
  - **R7.** Căn logo ASCII bên trái các dòng. Logo ngắn hơn số dòng thì thêm dòng trống (dòng 117–130).
  - **R8.** Tính độ rộng hộp, in từng dòng trong hộp (dòng 132–136).

---

### #94 `shortlink_view` — `common/views/shortlink.py:18-46` (CC 11)

- **Mục đích:** Trang đích cho mã ngắn (`/…/code`): chuyển người dùng tới trang phù hợp với quyền của họ, cho bài, hồ sơ diễn giả, hoặc tài khoản. Không có gì phù hợp thì 404.
- **Đầu ra:** `HttpResponseRedirect`, hoặc `Http404`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Bài có mã: nếu người dùng có quyền liệt kê bài của ban tổ chức, chuyển tới trang quản lý bài. Nếu có quyền xem bài công khai, chuyển tới trang công khai (dòng 19–24).
  - **R2.** Lấy các hồ sơ diễn giả có mã, mới nhất trước (dòng 25–29).
  - **R3.** Với mỗi hồ sơ, theo thứ tự:
    - có tài khoản và người dùng là quản trị viên của tài khoản đó: trang quản trị tài khoản (dòng 30–34);
    - người dùng có quyền liệt kê hồ sơ của ban tổ chức: trang quản lý hồ sơ (dòng 35–36);
    - hồ sơ là của chính người dùng: trang người dùng trong sự kiện (dòng 37–38).
  - **R4.** Với mỗi hồ sơ, nếu người dùng có quyền xem hồ sơ công khai: trang công khai của diễn giả (dòng 39–41).
  - **R5.** Tài khoản có mã này: nếu người dùng là quản trị viên của tài khoản, chuyển tới trang quản trị (dòng 42–45).
  - **R6.** Không có gì khớp: 404 (dòng 46).

---

### Ghi chú

- Hai hàm `SessionMiddleware.process_response` và `shortlink_view` có thứ tự kiểm tra quan trọng: `process_response` xóa cookie trước khi xem xét lưu phiên; `shortlink_view` kiểm tra quyền quản trị trước quyền liệt kê.
- Trong `shortlink_view`, vòng lặp đầu tiên có thể chuyển hướng ngay trên một hồ sơ, nên hồ sơ sau trong danh sách không được xét ở vòng này.

## Đợt 23 — 4 unit CC 12–13 trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Bản này đã sửa theo kết quả đối chiếu với mã nguồn.

---

### #59 `draw_dt_line` — `agenda/views/ascii.py:127-182` (CC 13)

- **Mục đích:** Vẽ một dòng thời gian của lịch ASCII: nhãn giờ (nếu là vạch chia giờ), và các ô của từng phòng với đường nối giữa các phòng.
- **Đầu vào:** `dt`, `is_tick`, `starting_events`, `running_events`, `ending_events` (dict theo phòng), `rooms`, `col_width`, `cards_by_id`.
- **Đầu ra:** chuỗi một dòng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Phần đầu: nhãn `HH:MM --` nếu là vạch chia giờ, không thì 8 khoảng trắng. Ký tự lấp là `-` cho vạch chia, khoảng trắng cho dòng khác (dòng 137–138).
  - **R2.** Phòng đầu tiên: nếu có sự kiện bắt đầu hoặc kết thúc, vẽ ký tự phân cách rồi `LR` lặp theo độ rộng cột. Nếu có sự kiện đang chạy, vẽ `UD` và thẻ của sự kiện. Còn lại: lấp đầy (dòng 140–150).
  - **R3.** Với mỗi cặp phòng liền kề: lấy ký tự nối bằng `get_line_parts`. Phòng sau có sự kiện đang chạy: thêm thẻ của sự kiện. Phòng sau có bắt đầu hoặc kết thúc: thêm `LR`. Còn lại: lấp đầy (dòng 152–171).
  - **R4.** Phòng cuối: có bắt đầu hoặc kết thúc thì ký tự phân cách, có sự kiện đang chạy thì `UD`, còn lại thì lấp đầy (dòng 173–181).
  - **R5.** Ghép các phần thành chuỗi (dòng 182).
- **Ghi chú:** `next(...)` lấy thẻ tiếp theo từ một iterator theo sự kiện. Nếu iterator đã cạn, sẽ có lỗi `StopIteration`. Hàm không kiểm tra điều này.

---

### #61 `RequestRequire.__init__` — `cfp/forms.py:103-158` (CC 13)

- **Mục đích:** Áp cấu hình ban tổ chức cho các trường của form CfP: hiển thị, bắt buộc, giới hạn độ dài, và giới hạn số thẻ. Lớp dùng chung cho form người nộp và form ban tổ chức.
- **Tiền điều kiện:** `self.event.cfp` có `settings`, `fields`, `tag_limits`; `Meta.request_require` là iterable các khóa.
- **Tác dụng phụ:** xóa trường, đổi `required`, `widget.is_required`, `widget.attrs`, `validators`, `help_text`, và thuộc tính `original_help_text`, `added_help_text`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `count_in` lấy từ `count_length_in` của cấu hình (dòng 105).
  - **R2.** Với mỗi khóa trong `request_require`: `visibility` lấy từ cấu hình CfP, mặc định từ `default_fields()[key]` (dòng 107–109).
  - **R3.** `visibility == "do_not_ask"`: xóa trường (dòng 110–111).
  - **R4.** Trường có trong form: `required` là `True` khi `visibility == "required"`, và `widget.is_required` đồng bộ theo (dòng 112–114).
  - **R5.** Lấy `min_length` và `max_length` từ cấu hình của trường (dòng 115–116).
  - **R6.** Có min hoặc max: đặt `data-minlength` và `data-maxlength` khi truthy, đặt `data-count-in`, thêm validator `validate_field_length` (dòng 117–130). Đặt `original_help_text` nếu chưa có, đặt `added_help_text`, và ghép `help_text` (dòng 131–137).
  - **R7.** Trường `tags` (dòng 138): được xử lý độc lập với `request_require`. Dù `tags` có nằm trong danh sách hay không, nếu trường có trong form thì luôn lấy `tag_limits`. Có min hoặc max: thêm validator `validate_tag_count`, đặt `added_help_text` và `help_text` có `.strip()` (dòng 139–156). Không có giới hạn nhưng có `original_help_text`: khôi phục `help_text` gốc (dòng 157–158).
- **Trường hợp biên:**
  - Dòng 107 gọi `default_fields()[key]` như đối số mặc định của `dict.get`. Biểu thức này được tính trước khi tra cứu, nên `KeyError` xảy ra khi khóa không có trong `default_fields()`, ngay cả khi khóa đó đã có trong `cfp.fields`.
  - Trường không có trong form (`self.fields.get(key)` trả `None`): bỏ qua toàn bộ R4–R6.
  - Dòng 136 không `.strip()`, nên `help_text` có khoảng trắng đầu khi `original_help_text` rỗng.

---

### #76 `update_check` — `common/update_check.py:65-118` (CC 12)

- **Mục đích:** Tác vụ định kỳ: gửi dữ liệu telemetry ẩn danh tới máy chủ pretalx để kiểm tra có bản cập nhật, và thông báo qua email khi có kết quả mới.
- **Đầu ra:** không.
- **Tác dụng phụ:** ghi `update_check_id`, `update_check_last`, `update_check_result`, `update_check_result_warning` vào cài đặt toàn cục; có thể gửi email thông báo; gửi HTTP POST.
- **Quy tắc nghiệp vụ:**
  - **R1.** Kiểm tra cập nhật đang tắt: thoát (dòng 68–69).
  - **R2.** Chưa có mã kiểm tra: tạo mã UUID (dòng 71–72).
  - **R3.** Chạy bằng `runserver` hoặc `devserver`: ghi kết quả `development`, ghi thời điểm, rồi thoát (dòng 74–77).
  - **R4.** Dựng payload: mã, phiên bản, phiên bản Python, thông tin cơ sở dữ liệu, số sự kiện tổng và công khai, danh sách plugin và phiên bản (dòng 79–92).
  - **R5.** Gửi POST tới máy chủ với timeout 30 giây và không thử lại. Lỗi `HTTPError`: ghi thời điểm và kết quả `unavailable`, thoát (dòng 93–104).
  - **R6.** Ghi thời điểm kiểm tra. Mã HTTP khác 200: ghi kết quả `http_error`, thoát (dòng 106–109).
  - **R7.** Đọc JSON trả về. Có cập nhật nếu phiên bản pretalx hoặc một plugin có `updatable` (dòng 111–114). Ghi cờ cảnh báo (dòng 115).
  - **R8.** Có cập nhật và kết quả khác kết quả trước: gửi email thông báo (dòng 116–117).
  - **R9.** Ghi kết quả mới (dòng 118).

---

### #84 `ReviewScoreCategoryForm.clean` — `submission/interfaces/forms/review.py:196-219` (CC 12)

- **Mục đích:** Kiểm tra không có hai điểm giống nhau trong cùng một hạng mục review.
- **Đầu ra:** `cleaned_data`. Lỗi được gắn vào các trường có điểm trùng, và lỗi chung.
- **Quy tắc nghiệp vụ:**
  - **R1.** Các trường `value_<id>` của nhãn mới không có nhãn tương ứng bị loại khỏi việc kiểm tra (dòng 198–202).
  - **R2.** Lấy giá trị các trường `value_*` không rỗng và không nằm trong danh sách loại ở R1 (dòng 203–209).
  - **R3.** Tìm các giá trị xuất hiện từ hai lần trở lên (dòng 210–212).
  - **R4.** Có giá trị trùng: thêm lỗi "A score cannot be used twice in the same review category." vào từng trường có giá trị trùng, và thêm một lỗi chung (dòng 213–218).
  - **R5.** Trả `cleaned_data` (dòng 219).
- **Trường hợp biên:** giá trị `None` không được tính là trùng, vì bị loại ở điều kiện lọc.

## Đợt 24 — 4 unit CC 13–14 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #51 `get_font_css` — `common/fonts.py:63-101` (CC 14)

- **Mục đích:** Sinh CSS cho font tùy chỉnh mà sự kiện đã chọn: các quy tắc `@font-face` và ghi đè biến CSS cho tiêu đề và văn bản.
- **Đầu vào:** `event`.
- **Đầu ra:** chuỗi CSS, hoặc `""` khi không có font tùy chỉnh nào được chọn.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không chọn font tiêu đề và font văn bản: `""` (dòng 72–73).
  - **R2.** Không có font nào có sẵn: `""` (dòng 76–77).
  - **R3.** Lấy các font đã chọn có trong danh sách font có sẵn. Không có font nào hợp lệ: `""` (dòng 79–86).
  - **R4.** Sinh quy tắc `@font-face` cho các font đã chọn bằng `get_font_definitions`. Có kết quả thì thêm vào (dòng 88–91).
  - **R5.** Tạo biến `--font-family-title` từ font tiêu đề, và `--font-family` từ font văn bản, mỗi biến có font dự phòng `var(--font-fallback)` (dòng 93–98).
  - **R6.** Gói biến trong `:root { … }` và ghép với phần `@font-face` (dòng 99–101).
- **Trường hợp biên:** chỉ chọn một trong hai font: chỉ có một biến được sinh, `:root` vẫn được tạo.

---

### #52 `process_image` — `common/image.py:124-184` (CC 14)

- **Mục đích:** Xử lý ảnh vừa tải lên: giảm kích thước, bỏ metadata, chuyển sang WebP, và tạo thumbnail nếu cần. Ảnh không đọc được thì xóa, trừ khi lỗi tải.
- **Đầu vào:** `image` (file trường ảnh); `generate_thumbnail=False`.
- **Đầu ra:** không.
- **Tác dụng phụ:** ghi file ảnh đã xử lý; có thể xóa file ảnh và thumbnail, cập nhật bản ghi; ghi log khi lỗi.
- **Quy tắc nghiệp vụ:**
  - **R1.** Lỗi khi tải ảnh: ghi log và giữ nguyên file, vì không xóa dữ liệu người dùng (dòng 130–136).
  - **R2.** Ảnh tải được nhưng rỗng hoặc không đúng định dạng cho phép (`img` là giá trị falsy):
    - trường không phải `ImageField`: thoát (dòng 138–139);
    - ngược lại: xóa file ảnh và các thumbnail có trong bản ghi, rồi lưu bản ghi với các trường đã xóa. Lỗi khi xóa được ghi log (dòng 141–161).
  - **R3.** Giảm kích thước trước, theo `IMAGE_DEFAULT_MAX_WIDTH` và `IMAGE_DEFAULT_MAX_HEIGHT`. Nếu hướng EXIF là 5, 6, 7 hoặc 8 (ảnh xoay 90 độ) thì đổi chiều giới hạn (dòng 164–167).
  - **R4.** Thu nhỏ ảnh theo giới hạn, rồi xoay theo EXIF và xóa thông tin xoay (dòng 168–169).
  - **R5.** Đường dẫn đích có đuôi `.webp`. Lưu ảnh dạng WebP vào trường qua `_save_image_as_webp` (dòng 172–176). Nếu hàm trả `False` (file đã bị thay bằng ảnh khác trong lúc xử lý): thoát (dòng 176–177).
  - **R6.** Đường dẫn đích khác đường dẫn gốc: xóa file gốc, lỗi bị bỏ qua (dòng 178–180).
  - **R7.** Yêu cầu tạo thumbnail: tạo thumbnail cho mọi kích thước từ ảnh đã xử lý (dòng 182–184).
- **Trường hợp biên:** ảnh gốc đã là `.webp` thì đường dẫn đích bằng đường dẫn gốc, không xóa file.

---

### #65 `EventDashboardView.get_context_data` — `orga/views/dashboard.py:314-466` (CC 13)

- **Mục đích:** Dựng dữ liệu cho bảng điều khiển sự kiện: các ô thống kê (theo thời gian, bài, diễn giả, email, review, plugin), kiểm tra kích hoạt, và các mục cần chú ý.
- **Đầu ra:** dict ngữ cảnh với `tiles`, `running_day`, `running_day_total` (nếu đang diễn ra), `activation_blockers`, `attention_items`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Quyền: cập nhật sự kiện, và cập nhật bài của ban tổ chức (dòng 325–328). Ô CfP được dựng bằng `get_cfp_tiles` (dòng 329–331).
  - **R2.** Trước ngày bắt đầu: thêm ô đếm ngược số ngày đến khi bắt đầu, ưu tiên 10 (dòng 332–342). Sau ngày kết thúc: thêm ô số ngày kể từ khi kết thúc, ưu tiên 80 (dòng 343–353). Đang diễn ra và ngày bắt đầu khác ngày kết thúc: thêm `running_day` và `running_day_total` (dòng 354–356).
  - **R3.** Đếm bài theo trạng thái: tổng bài có slot, được chấp nhận, đã xác nhận, bị từ chối, tổng bài, bài có trạng thái chờ (dòng 358–371).
  - **R4.** Có slot hoặc có bài được chấp nhận: thêm ô "sessions", với số lượng bằng số slot, hoặc bằng số chấp nhận cộng xác nhận nếu không có slot. Ưu tiên 55, có chú giải hai mục (dòng 372–399).
  - **R5.** Có bài: thêm ô "proposals", ưu tiên 60, có chú giải được chấp nhận và bị từ chối (dòng 400–424).
  - **R6.** Có diễn giả: thêm ô "speakers", ưu tiên 56. Không có diễn giả: thêm ô "submitters" (người nộp, kể cả chưa có tài khoản), ưu tiên 60 (dòng 425–444).
  - **R7.** Luôn thêm ô số email đã gửi, ưu tiên 80 (dòng 445–453).
  - **R8.** Thêm ô review và ô plugin, rồi sắp xếp theo `priority`, mặc định 100 khi thiếu (dòng 454–456).
  - **R9.** Kiểm tra kích hoạt (`activation_blockers`) chỉ khi có quyền cập nhật sự kiện và sự kiện chưa công khai (dòng 457–461).
  - **R10.** Các mục cần chú ý lấy từ số bài chờ và số bài được chấp nhận (dòng 462–465).
- **Ghi chú:** dòng 456 dùng `tile.get("priority") or 100`. Giá trị ưu tiên `0` (falsy) sẽ được coi như 100. Chú thích ở dòng 317 mô tả ô "go-live" có ưu tiên 0, nên cần kiểm tra xem có ô nào thực sự đặt ưu tiên 0 hay không.

---

### #67 `SubmissionOrgaForm._configure_attendee_signup_required` — `submission/interfaces/forms/submission.py:419-454` (CC 13)

- **Mục đích:** Cấu hình trường "đăng ký khán giả bắt buộc" của bài: ẩn khi tính năng tắt, và đặt nhãn cùng giá trị khởi tạo theo trạng thái bài.
- **Tác dụng phụ:** xóa trường, đổi `choices` và `initial`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tính năng `attendee_signup` tắt: xóa trường và thoát (dòng 420–422).
  - **R2.** Không có trường: thoát (dòng 423–425).
  - **R3.** Xác định kế thừa: bài được coi là yêu cầu đăng ký nếu track hoặc loại bài của bài yêu cầu đăng ký (dòng 428–434).
  - **R4.** Nhãn của lựa chọn mặc định hiển thị giá trị kế thừa, ví dụ "Default (currently: Requires signup)" (dòng 435–437).
  - **R5.** Lựa chọn: `unknown` (mặc định), `true`, `false` (dòng 438–442).
  - **R6.** Bài đã lưu và có giá trị `True`: khởi tạo `"true"`. Bài đã lưu và có giá trị `False`: khởi tạo `"false"` (dòng 443–452).
  - **R7.** Các trường hợp còn lại (bài mới, hoặc giá trị `None`): khởi tạo `"unknown"` (dòng 453–454).

---

### Ghi chú chung

- `process_image` (#52) và `get_font_css` (#51) đều có nhánh xử lý lỗi hoặc dữ liệu rỗng sớm. Chúng được đặc tả theo thứ tự xuất hiện trong thân hàm.
- `get_context_data` của bảng điều khiển (#65) là hàm tổng hợp nhiều truy vấn đếm. Mỗi ô có thể thêm hoặc không thêm tùy điều kiện dữ liệu, nên việc kiểm thử cần chuẩn bị dữ liệu cho từng nhánh.

## Đợt 25 — 3 unit CC 14 trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Bản này đã sửa theo kết quả đối chiếu với mã nguồn.

---

### #53 `EventDashboardView.get_attention_items` — `orga/views/dashboard.py:205-297` (CC 14)

- **Mục đích:** Tạo danh sách các việc cần ban tổ chức chú ý trên bảng điều khiển.
- **Đầu vào:** `can_change_settings`, `counts` (dict có `pending` và `accepted`).
- **Đầu ra:** danh sách dict mục, mỗi mục có `text`, `url`, `action`, và tùy chọn `count`, `warning`, `type`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Có quyền cập nhật cài đặt và sự kiện chưa công khai: thêm mục `live` (dòng 208–209).
  - **R2.** Có quyền cập nhật cài đặt và CfP đang mở: lấy chặn do mã truy cập (dòng 210–214).
    - Chặn `track` (mọi track đều yêu cầu mã): cảnh báo, liên kết tới trang track (dòng 215–225).
    - Chặn khác: cảnh báo, liên kết tới trang loại bài (dòng 226–236).
  - **R3.** Có bài đang chờ review của người dùng (`reviews_missing`): thêm mục với số đếm và liên kết review (dòng 237–249).
  - **R4.** Có bài có thay đổi chờ (`pending`): thêm mục, liên kết tới danh sách bài lọc theo mọi trạng thái chờ không phải nháp (dòng 250–267).
  - **R5.** Có bài được chấp nhận nhưng chưa xác nhận (`accepted`): thêm mục (dòng 268–281).
  - **R6.** Người dùng có quyền liệt kê thư trong hộp thư đi, và có thư đang chờ: thêm mục (dòng 282–296).
  - **R7.** Trả danh sách (dòng 297).

---

### #54 `UserSettings.post` — `orga/views/person.py:81-128` (CC 14)

- **Mục đích:** Xử lý các form trên trang cài đặt người dùng. Mỗi lần chỉ xử lý một form, theo thứ tự ưu tiên.
- **Đầu ra:** `redirect` về trang thành công, hoặc kết quả `get` khi không nhánh nào khớp.
- **Tác dụng phụ:** đổi thông tin đăng nhập, hồ sơ, token API; ghi nhật ký; đặt thông báo.
- **Quy tắc nghiệp vụ:** các nhánh được kiểm tra theo thứ tự, nhánh đầu tiên khớp được thực hiện.
  - **R1.** `form == cancel_email_change`: hủy yêu cầu đổi email, báo thành công (dòng 82–84).
  - **R2.** Form đăng nhập được gửi và hợp lệ: lưu. Báo thành công. Nếu có yêu cầu đổi email, báo đã gửi email xác nhận (dòng 85–93).
  - **R3.** Form hồ sơ được gửi và hợp lệ: lưu, báo thành công, ghi nhật ký `pretalx.user.profile.update` (dòng 94–97).
  - **R4.** Form token được gửi, người dùng là ban tổ chức nào đó, và form hợp lệ: tạo token. Hiển thị token mới một lần, kèm lời nhắc lưu lại. Ghi nhật ký `pretalx.user.token.create` (dòng 98–113).
  - **R5.** Có `tokenupgrade` (giá trị không rỗng) trong POST (dòng 114): tìm token của người dùng. Nếu có token: nâng cấp và báo thành công (dòng 115–118). Nếu không có token: không báo gì, nhánh vẫn khớp và không đi tới R7.
  - **R6.** Có `revoke` (giá trị không rỗng) trong POST (dòng 119): tìm token của người dùng trong phạm vi không bị giới hạn sự kiện. Nếu có token: thu hồi và báo thành công (dòng 120–124). Nếu không có token: không báo gì, nhánh vẫn khớp.
  - **R7.** Không nhánh nào khớp: không có form nào được gửi, hoặc form được gửi nhưng không hợp lệ, và không có `tokenupgrade` hoặc `revoke`: báo lỗi lưu thay đổi, render lại trang (dòng 125–127).
  - **R8.** Các nhánh khớp đều chuyển hướng về URL thành công (dòng 128), kể cả khi R5 hoặc R6 không tìm thấy token.
- **Trường hợp biên:**
  - `tokenupgrade` hoặc `revoke` với token không tồn tại: không có thông báo, vẫn chuyển hướng. Không rơi vào R7, nên người dùng không thấy lỗi nào.
  - Form đăng nhập được gửi nhưng không hợp lệ: chuỗi `elif` tiếp tục xét nhánh hồ sơ (R3) rồi các nhánh sau. Nếu không nhánh nào khớp thì rơi vào R7.
- **Ghi chú:** hành vi "không báo gì khi token không tồn tại" được ghi nhận từ mã (dòng 116–124), nhưng chưa rõ đây là thiết kế hay thiếu sót. Cần xác nhận với nhóm.

---

### #58 `apply_uploaded_options` — `submission/domain/question.py:42-90` (CC 14)

- **Mục đích:** Áp danh sách lựa chọn tải lên cho câu hỏi: thay toàn bộ, hoặc cập nhật theo khóa (thêm lựa chọn mới, đổi vị trí lựa chọn cũ).
- **Đầu vào:** bắt buộc từ khóa `question`, `options`, `replace`.
- **Tác dụng phụ:** xóa hoặc tạo lựa chọn và câu trả lời; cập nhật vị trí.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có lựa chọn: thoát (dòng 45–46).
  - **R2.** `replace` đúng: trong transaction, xóa mọi câu trả lời và lựa chọn của câu hỏi, rồi tạo lại các lựa chọn với vị trí từ 1 (dòng 48–54). Câu trả lời hiện có bị xóa cùng với lựa chọn.
  - **R3.** `replace` sai. Xác định `use_i18n`: lựa chọn đầu tiên là i18n và sự kiện đa ngôn ngữ (dòng 57).
  - **R4.** Không dùng i18n: chuẩn hóa lựa chọn thành chuỗi theo ngôn ngữ mặc định của sự kiện, để so khớp (dòng 60–64). Dùng i18n: khóa là chuỗi của lựa chọn hiện có (dòng 58–59).
  - **R5.** Với mỗi lựa chọn mới theo thứ tự: nếu khóa chưa có thì xếp vào danh sách tạo mới với vị trí `index + 1`. Nếu đã có mà vị trí khác, đổi vị trí và xếp vào danh sách cập nhật (dòng 68–76).
  - **R6.** Có lựa chọn mới: sinh mã định danh duy nhất cho số lượng đó, tạo đối tượng lựa chọn (dòng 78–88).
  - **R7.** Lưu hàng loạt lựa chọn mới (`bulk_create`) và cập nhật vị trí (`bulk_update`) (dòng 89–90). Danh sách rỗng không gây lỗi.
- **Trường hợp biên:** lựa chọn không đổi thứ tự và không mới: không có thao tác ghi.
- **Ghi chú:** với `replace=True`, mã xóa cả câu trả lời hiện có (dòng 48–54). Đặc tả chỉ mô tả hành vi theo mã.

## Đợt 26 — 3 unit CC 15–16 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #39 `talk_card` — `agenda/views/ascii.py:41-108` (CC 16)

- **Mục đích:** Sinh các dòng ASCII của một thẻ bài trong lịch văn bản: tiêu đề (cắt có dấu `…` nếu dài), tên diễn giả, mã ngôn ngữ, và các dòng trống để lấp đủ chiều cao thẻ.
- **Đầu vào:** `talk` (slot có `duration`, `submission` hoặc `description`); `col_width`.
- **Đầu ra:** generator các chuỗi dòng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Tiêu đề: lấy tiêu đề bài, hoặc mô tả slot nếu không có bài. Loại ký tự điều khiển, ngắt theo độ rộng `col_width - 4` (dòng 42–49).
  - **R2.** Chiều cao `height = duration // 5 - 1`. Số dòng tiêu đề tối đa: 1 nếu chiều cao ≤ 5, không thì `height - 4` (dòng 50, 53).
  - **R3.** Quá số dòng tối đa: giữ các dòng đầu, nối phần dư vào dòng cuối, cắt và thêm `…` (dòng 54–60).
  - **R4.** Chiều cao còn lại sau tiêu đề. Nếu ≤ 3 và có bài: tên diễn giả và mã ngôn ngữ nằm cùng một dòng (dòng 62–63).
  - **R5.** Tên diễn giả được cắt theo độ rộng (trừ 4 nếu ghép chung dòng), thêm `…` nếu dài hơn (dòng 64–72).
  - **R6.** Chiều cao > 4: dòng trống đầu thẻ (dòng 74–76).
  - **R7.** Mỗi dòng tiêu đề được in đậm, đệm đến độ rộng (dòng 77–79).
  - **R8.** Còn lại chiều cao sau tiêu đề > 2: dòng trống (dòng 80–82).
  - **R9.** Có tên diễn giả và ghép chung: một dòng tên và mã ngôn ngữ (dòng 83–89). Không ghép: dòng tên; nếu còn chiều cao > 4 thì thêm dòng trống; rồi dòng mã ngôn ngữ căn phải (dòng 90–100).
  - **R10.** Không có tên diễn giả nhưng có bài: chỉ dòng mã ngôn ngữ căn phải (dòng 101–106).
  - **R11.** Đệm dòng trống cho đủ chiều cao (dòng 107–108).
- **Trường hợp biên:** slot không có bài và không có tên: không có dòng diễn giả hay ngôn ngữ.

---

### #45 `activitylog_object_parts` — `common/log.py:504-560` (CC 15)

- **Mục đích:** Lấy phần hiển thị của một dòng nhật ký hoạt động: nhãn loại đối tượng, URL, và văn bản liên kết, theo loại đối tượng được ghi nhật ký.
- **Đầu vào:** `activitylog` (có `content_object`).
- **Đầu ra:** bộ ba `(text, url, link_text)`.
- **Quy tắc nghiệp vụ:** các loại được kiểm tra theo thứ tự; loại đầu tiên khớp được dùng.
  - **R1.** Bài: URL ban tổ chức của bài, tiêu đề đã escape, nhãn từ `_submission_label_text` (dòng 508–511).
  - **R2.** Nhận xét bài: URL phần nhận xét của bài với neo `#comment-<pk>`, tiêu đề bài, nhãn của bài (dòng 512–518).
  - **R3.** Review: URL review của bài, tiêu đề bài, nhãn của bài (dòng 519–522).
  - **R4.** Câu hỏi: URL câu hỏi, nội dung câu hỏi đã escape, nhãn "Custom field" (dòng 523–526).
  - **R5.** Lựa chọn: URL câu hỏi của lựa chọn, nội dung câu hỏi, nhãn "Custom field" (dòng 527–530).
  - **R6.** Câu trả lời: URL bài nếu có bài, không thì URL câu hỏi. Nội dung câu hỏi, nhãn "Response to custom field" (dòng 531–537).
  - **R7.** CfP: URL phần văn bản CfP, liên kết "Call for Proposals" (dòng 538–540).
  - **R8.** Mẫu thư: URL, nhãn "Email template", tiêu đề mẫu (dòng 541–544).
  - **R9.** Thư: URL, nhãn "Email", tiêu đề thư (dòng 545–548).
  - **R10.** Diễn giả: URL, nhãn "Speaker", tên hiển thị (dòng 549–552).
  - **R11.** Sự kiện: URL, nhãn "Event", tên sự kiện (dòng 553–556).
  - **R12.** Các loại khác: URL từ `generic_object_url`, văn bản liên kết là chuỗi của đối tượng (dòng 557–558).
  - **R13.** Văn bản liên kết rỗng thì dùng URL (dòng 559). Trả bộ ba (dòng 560).
- **Ghi chú:** ở các nhánh R1–R11, nhãn `text` chỉ được đặt khi cần; nhánh R7 không đặt `text`, nên `text` có giá trị rỗng.

---

### #46 `Command.handle` (lệnh `shell`) — `common/management/commands/shell.py:59-141` (CC 15)

- **Mục đích:** Mở shell Django đã gắn phạm vi một sự kiện: kiểm tra tham số sự kiện, gắn phạm vi, và (khi là shell tương tác) tạo tệp khởi động để biến `event` có sẵn.
- **Ngoại lệ:** `sys.exit(-1)` khi thiếu sự kiện hoặc sự kiện không tồn tại (dòng 84, 89).
- **Tác dụng phụ:** bật ghi log SQL tùy chọn; tạo và xóa tệp khởi động tạm; đặt biến môi trường `PYTHONSTARTUP`; in thông tin sự kiện.
- **Quy tắc nghiệp vụ:**
  - **R1.** Chế độ không tương tác: đặt `verbosity = 0` (dòng 60–61).
  - **R2.** `print_sql`: bật con trỏ gỡ lỗi và logger `django.db.backends` ở mức DEBUG, thêm handler xuất ra màn hình nếu chưa có (dòng 63–71).
  - **R3.** `unsafe_disable_scopes`: chạy lệnh cha với mọi phạm vi bị tắt và thoát (dòng 73–75).
  - **R4.** Không có tham số sự kiện: lỗi và thoát (dòng 77–84).
  - **R5.** Tìm sự kiện theo slug không phân biệt hoa thường. Không tìm thấy: lỗi và thoát (dòng 86–89). Lưu sự kiện (dòng 90).
  - **R6.** Không khởi động tương tác (`no_startup`, đã có `PYTHONSTARTUP`, hoặc không tương tác): chạy lệnh cha trong phạm vi sự kiện (dòng 92–100).
  - **R7.** Shell tương tác: tạo tệp tạm chứa dòng gán `event = Event.objects.get(slug=...)`, đặt `PYTHONSTARTUP` (dòng 102–113).
  - **R8.** Chọn giao diện: IPython nếu có và giao diện không phải `bpython` hoặc `python`. In thông tin sự kiện theo kiểu tương ứng (dòng 114–128).
  - **R9.** Chạy lệnh cha trong phạm vi sự kiện (dòng 130–131).
  - **R10.** `finally`: xóa `PYTHONSTARTUP` khỏi môi trường nếu còn, xóa tệp tạm nếu còn tồn tại (dòng 132–141).
- **Trường hợp biên:** tạo tệp tạm lỗi trước khi đặt `PYTHONSTARTUP`: `startup_file_name` vẫn được xét ở `finally`, nên vẫn dọn dẹp đúng.

---

### Ghi chú chung

- `talk_card` (#39) là hàm đồ họa thuần: không có tác dụng phụ, đầu ra phụ thuộc hoàn toàn vào độ dài tiêu đề, tên diễn giả, và thời lượng slot.
- `Command.handle` (#46) có tác dụng phụ trên môi trường tiến trình (`os.environ`) và hệ thống tệp, nên khi kiểm thử cần khôi phục môi trường sau mỗi trường hợp.

## Đợt 27 — 4 unit CC 17 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #31 `EventMiddleware.__call__` — `common/middleware/event.py:59-112` (CC 17)

- **Mục đích:** Middleware trung tâm: xác định sự kiện và tên miền từ request, chọn ngôn ngữ, kiểm tra plugin, xử lý CORS và CSP, và chạy request trong phạm vi sự kiện.
- **Đầu vào:** `request`.
- **Đầu ra:** `HttpResponse`.
- **Ngoại lệ:** `Http404` khi plugin không hiển thị được với sự kiện; lỗi `Resolver404` được truyền lại sau khi gắn sự kiện từ đường dẫn (dòng 66–70).
- **Quy tắc nghiệp vụ:**
  - **R1.** Gắn host, port, và đặt `uses_custom_domain=False`, `event=None` (dòng 60–63).
  - **R2.** Phân giải đường dẫn. Lỗi `Resolver404`: thử gắn sự kiện từ đường dẫn để dùng cho trang lỗi, rồi truyền lại lỗi (dòng 65–70).
  - **R3.** `is_orga_url` đúng khi namespace có `orga`, hoặc có `plugins` và đường dẫn bắt đầu bằng `/orga/` (dòng 72–74).
  - **R4.** Gắn sự kiện (dòng 76). Nếu xử lý tên miền trả về phản hồi: trả phản hồi đó (dòng 77–78).
  - **R5.** Chọn ngôn ngữ (dòng 80).
  - **R6.** Đường dẫn plugin trong sự kiện: nếu plugin hiển thị được và không nằm trong danh sách plugin bật của sự kiện, trả 404 (dòng 82–92).
  - **R7.** Xác định `is_exempt`: với namespace `agenda`, miễn trừ các URL `export`, `event.css`, `widget.messages`. Ngoài agenda, miễn trừ đường dẫn `/api/` (dòng 94–98).
  - **R8.** Trang ban tổ chức: xử lý riêng. Có phản hồi thì cập nhật CSP và trả về (dòng 100–103).
  - **R9.** Có sự kiện: chạy request trong phạm vi sự kiện. Không có: chạy bình thường (dòng 104–108).
  - **R10.** URL miễn trừ không có `Access-Control-Allow-Origin`: thêm `*` (dòng 110–111). Cập nhật CSP và trả response (dòng 112).

---

### #32 `LogMixin.log_action` — `common/models/mixins.py:71-120` (CC 17)

- **Mục đích:** Ghi một dòng nhật ký hoạt động cho đối tượng, kèm thay đổi (dữ liệu cũ và mới) nếu có.
- **Đầu vào:** `action`; `data`, `person`, `orga`, `content_object`, `old_data`, `new_data` (đều tùy chọn).
- **Đầu ra:** `ActivityLog` vừa tạo, hoặc `None`.
- **Ngoại lệ:** `TypeError` khi `data` không phải dict (dòng 105–107).
- **Quy tắc nghiệp vụ:**
  - **R1.** Đối tượng chưa lưu hoặc có khóa không phải số nguyên: không ghi, trả `None` (dòng 81–82).
  - **R2.** Hành động bắt đầu bằng `.`: nối với tiền tố nhật ký của lớp. Không có tiền tố: không ghi (dòng 84–88).
  - **R3.** Có `old_data` hoặc `new_data`: tính khác biệt sau khi bỏ khóa nhạy cảm. Không có khác biệt và không có `data`: không ghi. Có khác biệt: thêm khóa `changes` vào `data` (dòng 90–101).
  - **R4.** Có `data`: phải là dict, nếu không ném `TypeError` (dòng 103–107).
  - **R5.** Với khóa nhạy cảm có giá trị: thay bằng `********`. Giá trị rỗng giữ nguyên (dòng 108–110).
  - **R6.** Chuẩn hóa `data` qua chuyển đổi JSON (dòng 111).
  - **R7.** Tạo `ActivityLog` với người thực hiện, đối tượng (mặc định là chính đối tượng), loại hành động, dữ liệu, cờ orga, và các thông tin sự kiện (dòng 113–119).

---

### #34 `etag_cache_page` — `common/views/cache.py:87-137` (CC 17)

- **Mục đích:** Decorator cache trang có ETag: trả 304 khi ETag khớp, trả nội dung đã cache khi có, và tự học khóa cache khi cần.
- **Đầu vào:** `timeout`; các tham số từ khóa `cache_alias`, `key_prefix`, `server_timeout`, `request`, `request_args`, `request_kwargs`, `handler`, `headers`.
- **Đầu ra:** `HttpResponse`.
- **Quy tắc nghiệp vụ:**
  - **R1.** `server_timeout` mặc định bằng `timeout` (dòng 99). `key_prefix` là hàm thì gọi với request và tham số (dòng 101–102).
  - **R2.** Lấy ETag yêu cầu và khóa cache. Có khóa thì lấy ETag hiện tại từ cache bằng khóa `<khóa>_etag` (dòng 104–107).
  - **R3.** ETag hiện tại và ETag yêu cầu khác nhau: bỏ ETag hiện tại (dòng 109–110). Trùng nhau: trả 304 (dòng 111–112).
  - **R4.** Có nội dung đã cache: trả nội dung đó (dòng 114–115).
  - **R5.** Chạy handler qua `cache_page` với `server_timeout`. Response không nên cache: trả response (dòng 117–121).
  - **R6.** Chưa có khóa cache: học khóa từ response (dòng 123–125).
  - **R7.** Chưa có ETag hiện tại: tính từ response và lưu vào cache (dòng 127–129).
  - **R8.** ETag yêu cầu trùng ETag hiện tại: trả 304 (dòng 133–134).
  - **R9.** Gắn header `ETag` và trả response (dòng 136–137).

---

### #35 `orga_events` (context processor) — `orga/context_processors.py:23-82` (CC 17)

- **Mục đích:** Thêm dữ liệu cho mọi template ban tổ chức: điều hướng toàn cục, điều hướng sự kiện, phần `<head>` từ plugin, và phiên cho tên miền tùy chỉnh.
- **Đầu ra:** dict ngữ cảnh.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không phải trang `/orga/`: trả `{}` (dòng 27–28).
  - **R2.** Không có người dùng hoặc người chưa đăng nhập: trả ngữ cảnh cơ bản chỉ có `settings` (dòng 30–31).
  - **R3.** Không có sự kiện trong request: thêm `nav_global` từ tín hiệu, bỏ mục rỗng, và trả (dòng 33–41).
  - **R4.** Có sự kiện: gom danh sách mục điều hướng từ tín hiệu `nav_event`, chỉ lấy phản hồi là danh sách (dòng 43–47).
  - **R5.** Thêm `nav_settings` từ tín hiệu, và `nav_settings_expanded` khi đường dẫn khớp một mục cài đặt (dòng 48–53).
  - **R6.** Thêm `html_head` ghép từ phản hồi tín hiệu `html_head` (dòng 54–56).
  - **R7.** Sự kiện có tên miền tùy chỉnh, và (sự kiện chưa công khai và có quyền xem sự kiện, hoặc có quyền xem lịch WIP): nếu phiên con trên tên miền tùy chỉnh chưa có hoặc không còn tồn tại, tạo phiên mới liên kết với phiên hiện tại, và đánh dấu `new_session`. Có phiên con hợp lệ: `new_session` là phiên đó (dòng 60–78).
  - **R8.** Thêm `pagination_sizes` là `[50, 100, 250]` (dòng 80). Trả ngữ cảnh (dòng 82).

---

### Ghi chú chung

- `EventMiddleware.__call__` (#31) và `orga_events` (#35) đều phụ thuộc vào tín hiệu (`signal`) do plugin đăng ký. Đặc tả chỉ mô tả hợp đồng của hàm với tín hiệu, không mô tả nội dung từng plugin.
- `etag_cache_page` (#34) có nhiều nhánh trả 304. Các nhánh cần được kiểm thử riêng: ETag yêu cầu khớp cache, khớp sau khi tính, và không khớp.

## Đợt 28 — 4 unit CC 19 còn lại trong mẫu 400

Nguồn mã: `src/pretalx/` trong repo mchienn/pretalx. `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #20 `draw_grid_for_day` — `agenda/views/ascii.py:185-234` (CC 19)

- **Mục đích:** Vẽ lịch ASCII dạng lưới cho một ngày: một hàng tiêu đề tên phòng, rồi mỗi 5 phút một dòng, với các thẻ bài và đường nối giữa các phòng.
- **Đầu vào:** `day` (dict có `rooms`, `first_start`, `last_end`); `col_width=20`.
- **Đầu ra:** chuỗi nhiều dòng, hoặc `None` khi ngày không có bài.
- **Quy tắc nghiệp vụ:**
  - **R1.** Gom mọi bài của mọi phòng và sắp theo giờ bắt đầu. Không có bài: `None` (dòng 186–191).
  - **R2.** Giờ bắt đầu và kết thúc toàn cục: lấy `first_start` và `last_end` của ngày. Thiếu thì lấy min giờ bắt đầu và max giờ kết thúc địa phương của các bài (dòng 193–194).
  - **R3.** Dựng dict tên phòng → danh sách bài, đã loại ký tự điều khiển khỏi tên phòng. Dựng thẻ ASCII cho từng bài (dòng 195–198).
  - **R4.** Dòng tiêu đề: tên các phòng, mỗi tên đệm đến `col_width - 2`, ngăn cách bằng ` | ` (dòng 199–200).
  - **R5.** Vạch chia giờ là các mốc `:00` và `:30` (dòng 201–203). Các dòng lưới là mọi mốc 5 phút (dòng 205–207).
  - **R6.** Với mỗi mốc: tìm theo phòng bài bắt đầu đúng mốc, bài đang chạy (bắt đầu trước và kết thúc sau mốc), và bài kết thúc đúng mốc (dòng 208–221).
  - **R7.** Vẽ dòng bằng `draw_dt_line`, với cờ vạch chia nếu mốc thuộc tập vạch (dòng 222–233). Ghép các dòng bằng ký tự xuống dòng (dòng 234).
- **Ghi chú:** `next(...)` trong R6 chỉ lấy bài đầu tiên thỏa điều kiện. Với lịch có hai bài chồng nhau trong cùng phòng, chỉ bài đầu tiên được vẽ.

---

### #22 `resolve_log_changes` — `common/log.py:193-251` (CC 19)

- **Mục đích:** Chuyển dữ liệu thay đổi trong nhật ký thành dict hiển thị: nhãn, trường, và giá trị cũ, mới đã định dạng cho từng khóa.
- **Đầu vào:** `activitylog` (có `data` chứa khóa `changes`, `content_object`, `event`).
- **Đầu ra:** dict `{khóa: thông_tin_hiển_thị}`, hoặc `None` khi không có thay đổi hoặc không có đối tượng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Không có `data`, không có `changes`, hoặc không có `content_object`: `None` (dòng 194–201).
  - **R2.** Với mỗi thay đổi: sao chép thông tin. Bỏ qua khi cả `old` và `new` đều falsy (dòng 203–206). Giá trị `0` hoặc chuỗi rỗng coi như rỗng.
  - **R3.** Khóa `question-<pk>`: nếu nhật ký có sự kiện và câu hỏi tồn tại trong sự kiện, gắn câu hỏi và nhãn là nội dung câu hỏi (dòng 207–214).
  - **R4.** Khóa là trường cài đặt của form của đối tượng: gắn trường form và nhãn. Với `locales` hoặc `content_locales`, thêm bảng lựa chọn tên ngôn ngữ (dòng 215–222).
  - **R5.** Khóa có dấu chấm (cài đặt JSON lồng): nhãn là phần sau dấu chấm, thay `_` bằng khoảng trắng và viết hoa (dòng 223–224).
  - **R6.** Còn lại: tra cứu trường model theo khóa.
    - Trường có tồn tại: gắn trường và nhãn. Quan hệ ngược hoặc nhiều-nhiều: nhãn là tên số nhiều của model liên kết (dòng 226–232).
    - Khóa ngoại: `old_display` và `new_display` theo `resolve_foreign_key` (dòng 233–240).
    - Nhiều-nhiều: `old_display` và `new_display` theo `resolve_many_to_many` (dòng 241–247).
    - Không tồn tại (`FieldDoesNotExist`): nhãn là `EXTRA_CHANGE_LABELS` hoặc khóa viết hoa (dòng 248–249).
  - **R7.** Lưu kết quả cho khóa và trả về dict (dòng 250–251).

---

### #24 `check_access_permissions` — `event/validators/organiser.py:9-74` (CC 19)

- **Mục đích:** Kiểm tra tổ chức còn đủ phạm vi quyền sau khi nhóm hoặc quyền thay đổi. Lỗi nghiêm trọng thì chặn thay đổi, cảnh báo nhẹ thì trả về danh sách.
- **Đầu vào:** `organiser`; `exclude_team=None` (để thử xóa một nhóm).
- **Đầu ra:** danh sách `(mã, thông_điệp)` cảnh báo.
- **Ngoại lệ:** `ValidationError` khi không có nhóm nào có quyền thay đổi nhóm (dòng 28–33), hoặc khi một sự kiện không có nhóm nào truy cập được (dòng 55–62).
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy các nhóm của tổ chức có ít nhất một thành viên, bỏ nhóm `exclude_team` nếu có. Nạp trước giới hạn sự kiện (dòng 19–27).
  - **R2.** Không có nhóm nào có quyền thay đổi nhóm: lỗi nghiêm trọng (dòng 28–33).
  - **R3.** Không có nhóm nào có quyền tạo sự kiện: cảnh báo `no_can_create_events` (dòng 34–40).
  - **R4.** Không có nhóm nào có quyền thay đổi thiết lập tổ chức: cảnh báo `no_can_change_organiser_settings` (dòng 41–49).
  - **R5.** Với mỗi sự kiện của tổ chức: nhóm truy cập được là nhóm có `all_events` hoặc có sự kiện trong `limit_events` (dòng 51–54).
  - **R6.** Sự kiện không có nhóm nào truy cập được: lỗi nghiêm trọng, nêu tên sự kiện (dòng 55–62).
  - **R7.** Trong các nhóm truy cập được, không có nhóm nào có quyền thay đổi thiết lập sự kiện: cảnh báo `no_can_change_event_settings` kèm tên sự kiện (dòng 63–73).
  - **R8.** Trả danh sách cảnh báo (dòng 74).
- **Ghi chú:** R2 và R6 là lỗi chặn; R3, R4, R7 chỉ là cảnh báo. Hàm được gọi trong transaction, nên lỗi chặn sẽ hoàn tác thay đổi.

---

### #25 `missing_questions_for_speaker` — `submission/domain/queries/question.py:137-182` (CC 19)

- **Mục đích:** Liệt kê các câu hỏi mà diễn giả chưa trả lời đầy đủ, theo bài (câu hỏi bài) và theo hồ sơ (câu hỏi diễn giả).
- **Đầu vào:** bắt buộc từ khóa `speaker`, `submissions`, `questions`.
- **Đầu ra:** danh sách câu hỏi thiếu. Mỗi câu hỏi xuất hiện tối đa một lần, vì vòng lặp dừng ở bài thiếu đầu tiên của mỗi câu hỏi bài (dòng 166–167).
- **Quy tắc nghiệp vụ:**
  - **R1.** Lấy các bài của diễn giả trong `submissions` (dòng 139).
  - **R2.** Câu hỏi có đích là bài (dòng 140–142). Câu hỏi có đích là diễn giả và áp dụng cho ít nhất một bài của diễn giả (dòng 143–148).
  - **R3.** Có câu hỏi bài và có bài: nạp câu trả lời theo cặp (câu hỏi, bài) (dòng 151–159).
  - **R4.** Với mỗi câu hỏi bài và mỗi bài mà câu hỏi áp dụng được: nếu không có câu trả lời hoặc câu trả lời chưa được coi là đã trả lời, thêm câu hỏi và chuyển sang câu hỏi tiếp theo (dòng 160–167).
  - **R5.** Có câu hỏi diễn giả: nạp câu trả lời theo câu hỏi cho diễn giả này (dòng 169–177).
  - **R6.** Với mỗi câu hỏi diễn giả: không có câu trả lời hoặc chưa trả lời: thêm (dòng 178–181).
  - **R7.** Trả danh sách (dòng 182).
- **Trường hợp biên:** diễn giả không có bài thì không có câu hỏi bài nào thiếu, nhưng câu hỏi diễn giả vẫn được xét.

---

### Ghi chú chung

- `draw_grid_for_day` (#20) là hàm vẽ thuần, phụ thuộc vào dữ liệu ngày và `draw_dt_line`/`talk_card` của đợt trước.
- `resolve_log_changes` (#22) và `missing_questions_for_speaker` (#25) có nhiều nhánh theo kiểu dữ liệu (`match`/`isinstance`), nên cần kiểm thử theo từng loại trường.
- `check_access_permissions` (#24) được gọi trong transaction. Lỗi nghiêm trọng là `ValidationError`; cảnh báo là danh sách trả về.

## Đợt 29 — `render_diff` (CC 20)

Nguồn mã: `src/pretalx/common/text/diff.py` (repo mchienn/pretalx). `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #17 `render_diff` — `common/text/diff.py:88-155` (CC 20)

- **Mục đích:** Dựng HTML so sánh giá trị cũ và mới cho nhật ký thay đổi. Với chuỗi đủ dài và khác nhau, hiển thị khác biệt theo từ. Các trường hợp còn lại, hiển thị Markdown nếu có.
- **Đầu vào:** `old_value`, `new_value` (bất kỳ kiểu); `threshold=None` (ngưỡng độ dài để bật so sánh); `markdown=True`.
- **Đầu ra:** dict. Các khóa có thể có: `is_diff` (luôn có), `old_html` và `new_html` (có khi có HTML để hiển thị).
- **Quy tắc nghiệp vụ:**
  - **R1.** Chuyển `old_value` và `new_value` thành chuỗi, `None` thành chuỗi rỗng (dòng 100–101).
  - **R2.** Điều kiện bật so sánh (`should_diff`) cần đủ cả bốn: cả hai giá trị là chuỗi hoặc `None`; cả hai đều truthy (không rỗng); và hoặc không có ngưỡng, hoặc một trong hai chuỗi có độ dài đạt ngưỡng (dòng 103–109).
  - **R3.** Không bật so sánh: đặt `is_diff=False`. Nếu `markdown` tắt: trả ngay (dòng 111–114). Nếu bật: với mỗi giá trị mà `detect_markdown` nhận ra, thêm `old_html` hoặc `new_html` là Markdown đã render (dòng 115–119).
  - **R4.** Bật so sánh: tách hai chuỗi thành token theo từ, chuyển token thành ký tự, rồi tính khác biệt bằng `diff_match_patch` và làm gọn theo ngữ nghĩa (dòng 121–125).
  - **R5.** Với mỗi đoạn khác biệt:
    - đoạn xóa (`DIFF_DELETE`): thêm vào HTML cũ dưới dạng `del`. Cập nhật trạng thái đầu dòng bằng việc đoạn kết thúc bằng xuống dòng hay không (dòng 134–136);
    - đoạn thêm (`DIFF_INSERT`): thêm vào HTML mới dưới dạng `ins`, cập nhật trạng thái đầu dòng tương tự (dòng 137–139);
    - đoạn giữ nguyên: escape và thêm vào cả hai HTML (dòng 140–143).
  - **R6.** Nếu `markdown` bật và một trong hai chuỗi gốc có Markdown: render Markdown cho cả hai HTML (dòng 147–149).
  - **R7.** Trả `is_diff=True` cùng `old_html` và `new_html` đã đánh dấu an toàn (dòng 151–154).
- **Trường hợp biên:**
  - Một giá trị là `""` hoặc `None`: không so sánh; `is_diff=False`.
  - Giá trị không phải chuỗi (ví dụ số): không so sánh, và `detect_markdown` trả `False` cho giá trị không phải chuỗi, nên không có HTML.
  - Hai chuỗi giống hệt nhau (đã đủ điều kiện R2): vẫn tạo HTML so sánh, chỉ có đoạn giữ nguyên.
- **Ghi chú:**
  - Docstring nói dict có khóa `old` và `new` khi không so sánh, nhưng mã ở dòng 112 chỉ đặt `is_diff=False`. Không có khóa `old` hay `new` trong kết quả. Docstring cần sửa, hoặc mã cần bổ sung.
  - Hàm dùng `diff_match_patch` và `_tokens_to_chars`, `_render_change`, `escape`, `render_markdown`, và `detect_markdown` từ cùng module.

## Đợt 30 — `nav_typeahead` (CC 22)

Nguồn mã: `src/pretalx/orga/views/typeahead.py` (repo mchienn/pretalx). `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Bản này đã sửa theo kết quả đối chiếu với mã nguồn.

---

### #15 `nav_typeahead` — `orga/views/typeahead.py:84-224` (CC 22)

- **Mục đích:** Endpoint gợi ý tìm kiếm trên thanh điều hướng ban tổ chức: trả về tổ chức, sự kiện, bài, người dùng quản trị, và diễn giả khớp với truy vấn, có phân trang.
- **Đầu vào (tham số GET):** `query` (chuỗi, mặc định rỗng), `organiser` (khóa tổ chức, tùy chọn), `page` (mặc định 1).
- **Đầu ra:** `JsonResponse` với `results` (danh sách mục đã serialize) và `pagination.more`. Khi truy vấn rỗng: `results`, `has_more_events`, và `pagination` với `more=False`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Truy vấn được chuyển thành chuỗi JSON rồi bỏ hai dấu ngoặc kép ngoài (dòng 86): `json.dumps(str(query))[1:-1]`. Đây là cách escape khi đưa vào bộ lọc.
  - **R2.** `page` lấy từ GET. Giá trị không phải số nguyên bị bỏ qua, giữ mặc định 1 (dòng 87–89).
  - **R3.** Sự kiện: lấy các sự kiện người dùng có ít nhất một quyền, lọc theo tên, slug, tên miền tùy chỉnh, tên hoặc slug tổ chức, sắp theo ngày bắt đầu giảm dần (dòng 91–102).
  - **R4.** Truy vấn rỗng: trả tối đa 5 sự kiện đầu tiên đã serialize, cờ `has_more_events` khi có hơn 5, và `pagination.more=False` (dòng 104–116).
  - **R5.** Truy vấn không rỗng: `show_user` đúng khi email hoặc tên người dùng chứa truy vấn (không phân biệt hoa thường) (dòng 118–120).
  - **R6.** Tổ chức: các tổ chức mà người dùng có nhóm, đếm sự kiện, sắp theo số sự kiện giảm dần (dòng 122–128). Nếu có `organiser` và `show_user`: lọc theo tên, slug, hoặc khóa `organiser`. Ngược lại: lọc theo tên hoặc slug (dòng 129–134).
  - **R7.** Có `organiser`: tìm tổ chức đó trong danh sách đã lọc, không có thì `None` (dòng 136–137).
  - **R8.** Bài và diễn giả chỉ tìm khi truy vấn có ít nhất 3 ký tự (dòng 141).
    - Bài: lấy các sự kiện người dùng có quyền thay đổi bài (không gồm sự kiện chỉ có quyền reviewer). Tìm theo tiêu đề chứa, hoặc mã bắt đầu bằng truy vấn (dòng 146–157).
    - Diễn giả: tìm theo tên hiệu lực, email khớp chính xác, mã người dùng hoặc mã hồ sơ bắt đầu bằng truy vấn. Phạm vi sự kiện theo `speaker_access_events_for_user`. Chỉ giữ diễn giả có ít nhất một bài (dòng 164–182).
  - **R9.** Người dùng quản trị: tìm người dùng theo tên, email chứa truy vấn, hoặc mã bắt đầu bằng truy vấn, sắp theo email (dòng 184–190).
  - **R10.** Phân trang: kích thước trang 20, offset `(page - 1) * 20` (dòng 192–193). Ghép kết quả theo thứ tự: người dùng hiện tại (nếu `show_user`), tổ chức, sự kiện, bài, quản trị viên, diễn giả. Mỗi nhóm lấy đúng một trang (dòng 194–204).
  - **R11.** Có `show_user` và `organiser`: chuyển tổ chức hiện tại lên vị trí thứ hai, sau người dùng (dòng 206–210).
  - **R12.** Sắp kết quả sao cho mục có `exact` đứng trước, rồi xóa khóa `exact` khỏi mọi mục (dòng 212–214).
  - **R13.** Tổng số = tổng số đếm của tổ chức, sự kiện, bài, quản trị viên, diễn giả (dòng 216–222). `more` là `total >= offset + 20` (dòng 223).
- **Trường hợp biên:**
  - Truy vấn rỗng với sự kiện, không tổ chức, không bài: vẫn trả đúng cấu trúc rỗng.
  - Truy vấn dưới 3 ký tự: không có bài và diễn giả.
  - Người dùng không phải quản trị viên: không có người dùng quản trị.
  - `total == offset + 20` đúng bằng: `more` là `True` dù không còn trang sau. Đây là điều kiện `>=`, không phải `>`.
  - `page` nhỏ hơn 1 (ví dụ 0 hoặc số âm) cho `offset` âm. Mã không chặn trường hợp này.
- **Ghi chú:**
  - R1: chuỗi truy vấn đi qua `json.dumps`, nên ký tự như dấu ngoặc kép hoặc dấu gạch chéo ngược được escape trước khi lọc. Truy vấn có các ký tự này có thể không khớp dữ liệu gốc. Cần kiểm tra thực tế.
  - R13 và dòng 223: điều kiện `total >= offset + 20` có thể là off-by-one. Khi tổng số đúng bằng `offset + 20`, không còn trang sau nhưng `more` vẫn là `True`. Nếu ý đồ là "còn trang sau" thì cần `>`. Cần xác nhận với nhóm.
  - Phân trang: `page <= 0` cho `offset` âm. Với slice Python, chỉ số âm được hiểu theo chiều từ cuối, nên kết quả có thể không đúng trang. Cần kiểm tra và có thể cần chặn `page < 1`.
  - Tổng số đếm (R13) thực hiện nhiều truy vấn `count()`, mỗi truy vấn chạy lại cả bộ lọc.

## Đợt 31 — `change_row` (CC 25)

Nguồn mã: `src/pretalx/common/templatetags/history.py` (repo mchienn/pretalx). `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #10 `change_row` — `common/templatetags/history.py:64-141` (CC 25)

- **Mục đích:** Tag template cho lịch sử thay đổi: dựng dữ liệu một dòng hiển thị cho một trường đã thay đổi, với giá trị cũ và mới được định dạng theo kiểu trường (boolean, lựa chọn, danh sách, ngôn ngữ, khác biệt văn bản).
- **Đầu vào:** `context` (có `request`); `field` (tên trường); `change` (dict thay đổi, xem #22); `log` (dòng nhật ký, có `content_object`).
- **Đầu ra:** dict `{"rows": [...], "field": field}`. Mỗi dòng có `label`, `old`, `new`, `question`, và tùy chọn `preformatted`, `diff_data`, `language`, `rowspan`.
- **Quy tắc nghiệp vụ:**
  - **R1.** Ngôn ngữ hiển thị: ngôn ngữ của sự kiện nếu có, không thì ngôn ngữ hiện tại (dòng 67–68).
  - **R2.** Đọc câu hỏi, giá trị cũ, mới, trường model, và trường form từ `change` (dòng 69–73).
  - **R3.** Nhãn: nội dung câu hỏi nếu có, không thì `label` của thay đổi, không thì tên trường. Nếu không phải câu hỏi, viết hoa chữ đầu (dòng 74–78).
  - **R4.** Dòng kết quả khởi tạo với nhãn, giá trị cũ và mới thô, và câu hỏi (dòng 80–85).
  - **R5.** Có `old_display` hoặc `new_display`: dùng các giá trị hiển thị đó, mặc định là giá trị thô (dòng 87–89).
  - **R6.** Trường boolean (theo model hoặc form): hiển thị cả hai giá trị bằng `render_boolean` (dòng 90–94).
  - **R7.** Có lựa chọn (từ `change` hoặc từ trường form): hiển thị nhãn của giá trị cũ và mới theo lựa chọn (dòng 95–97).
  - **R8.** Giá trị cũ hoặc mới là danh sách hoặc bộ: hiển thị bằng `render_list` (dòng 98–100).
  - **R9.** Model có phương thức `get_<trường>_display`: dùng `get_display` cho cả hai giá trị (dòng 101–103).
  - **R10.** Giá trị cũ hoặc mới là dict (đa ngôn ngữ):
    - nếu một bên không phải dict, chuyển thành dict một khóa. Khóa là ngôn ngữ duy nhất của bên kia, nếu bên kia chỉ có một ngôn ngữ, và ngược lại là ngôn ngữ hiện tại (dòng 105–110);
    - tập ngôn ngữ là hợp hai bên. Với mỗi ngôn ngữ: tạo dòng với giá trị cũ, mới, ngôn ngữ, và khác biệt từ `render_diff` (dòng 112–127);
    - dòng đầu tiên mang nhãn và `rowspan` bằng số ngôn ngữ. Trả ngay các dòng này (dòng 128–130).
  - **R11.** Còn lại: đánh dấu `preformatted` nếu trường là `FileField`. Khác biệt văn bản bằng `render_diff`, với Markdown khi không phải file (dòng 131–135). Nếu là file: định dạng khác biệt bằng `preformat_diff` (dòng 136–139).
  - **R12.** Trả một dòng (dòng 141).
- **Trường hợp biên:**
  - R10 với hai dict đều rỗng: tập ngôn ngữ rỗng, `rows[0]` gây `IndexError`. Trường hợp này không xảy ra qua đường `resolve_log_changes`, vì thay đổi có cả `old` và `new` đều falsy bị loại trước đó (xem #22). Nếu hàm được gọi trực tiếp với hai dict rỗng, sẽ lỗi.
  - R10 với một bên là dict một khóa và bên kia là chuỗi: chuỗi được gói vào khóa của dict kia, nên hai bên có cùng ngôn ngữ.
  - R3: nhãn rỗng và không có câu hỏi thì dùng tên trường.
- **Ghi chú:**
  - R10 không xử lý `IndexError` khi tập ngôn ngữ rỗng (xem trường hợp biên).
  - R7 dùng `resolve_choices`, và R9 dùng `get_display`. Hai hàm này nằm ngoài đặc tả này.
  - Biểu thức `change.get("choices") or form_field_choices(form_field)` ở dòng 95 dùng toán tử `or`, nên nếu `choices` là chuỗi rỗng hoặc danh sách rỗng thì hàm `form_field_choices` vẫn được gọi.

## Đợt 32 — `form_media` (CC 26)

Nguồn mã: `src/pretalx/common/templatetags/form_media.py` (repo mchienn/pretalx). `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #7 `form_media` — `common/templatetags/form_media.py:33-93` (CC 26)

- **Mục đích:** Tag template gộp toàn bộ tài nguyên media (JS và CSS) của các form, formset, và bảng trong một template, rồi trả về một lần duy nhất. Mục đích là tránh thêm cùng một tài nguyên nhiều lần.
- **Đầu vào:** `context` (ngữ cảnh template, có thể ghi); `always_base=False`; `extra_js`, `extra_css` (chuỗi phân tách bằng dấu phẩy, tùy chọn); `table_media=False`.
- **Đầu ra:** `forms.Media`, hoặc chuỗi rỗng khi tag đã được gọi trước đó trong cùng template.
- **Tác dụng phụ:** đặt khóa `__form_media_only_once` trong ngữ cảnh template. Lần gọi sau trong cùng ngữ cảnh sẽ trả về rỗng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Nếu ngữ cảnh đã có khóa `__form_media_only_once`: trả chuỗi rỗng (dòng 39–42).
  - **R2.** Đánh dấu khóa trong ngữ cảnh. Khởi tạo `media` rỗng (dòng 43, 45).
  - **R3.** Với mỗi mục trong ngữ cảnh (đã làm phẳng):
    - **formset:** cộng media của form đầu tiên. Nếu formset rỗng, cộng media của `empty_form` (lỗi bị bỏ qua). Sau đó đặt `media = DEFAULT_FORM_MEDIA + DEFAULT_FORMSET_MEDIA + media` (dòng 47–55);
    - **form:** cộng media của form (dòng 56–57);
    - **Media:** cộng trực tiếp (dòng 58–59);
    - **list hoặc set không rỗng** có phần tử đầu là form: nếu tên mục là `extra_forms`, cộng media của mọi form con trong danh sách. Các trường hợp khác, cộng media của phần tử đầu (dòng 60–72).
  - **R4.** Nếu `always_base` đúng, hoặc media có JS hoặc CSS: thêm `DEFAULT_FORM_MEDIA` vào đầu (dòng 73–74).
  - **R5.** Với `table_media`:
    - lấy `table` từ ngữ cảnh. Nếu có `filterset` trong ngữ cảnh hoặc `table.filterset`: cộng `FILTER_MEDIA` (dòng 76–80);
    - có `table`: cộng `DEFAULT_TABLE_MEDIA` (dòng 81–82). Nếu bảng có `configuration_form`: cộng media của form đó (dòng 83–84). Nếu bảng có `exportable`: cộng media của `export_form` và `export_form.columns_form` (dòng 85–86).
  - **R6.** `extra_js`: tách theo dấu phẩy, tạo script không trì hoãn (`defer=""`) cho mỗi tệp (dòng 87–90).
  - **R7.** `extra_css`: tách theo dấu phẩy, gán cho nhóm `all` (dòng 91–92).
  - **R8.** Trả `media` (dòng 93).
- **Trường hợp biên:**
  - Tag được gọi lần hai trong cùng ngữ cảnh: trả chuỗi rỗng, không tính media lại.
  - Formset rỗng: dùng media của `empty_form`. Nếu `empty_form` cũng lỗi, không cộng gì.
  - Danh sách form rỗng hoặc có phần tử đầu không phải form: không cộng gì.
  - Bảng có `exportable` nhưng thiếu `columns_form`: lỗi `AttributeError` ở dòng 86 (không được bảo vệ).
- **Ghi chú:**
  - Kiểu trả về không đồng nhất: chuỗi rỗng khi đã gọi trước, `forms.Media` trong các trường hợp còn lại.
  - Mục R3 đặt `media` theo kiểu prepend, nên media đã cộng trước đó vẫn được giữ.
  - Thứ tự xử lý phụ thuộc thứ tự mục trong `context.flatten()`, nên thứ tự media trong kết quả không cố định nếu ngữ cảnh thay đổi.

## Đợt 33 — `SubmissionOrgaForm.__init__` (CC 30)

Nguồn mã: `src/pretalx/submission/interfaces/forms/submission.py` (repo mchienn/pretalx). `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`.

---

### #3 `SubmissionOrgaForm.__init__` — `submission/interfaces/forms/submission.py:320-417` (CC 30)

- **Mục đích:** Dựng form bài dành cho ban tổ chức: lấy lịch hiện tại của bài để điền sẵn phòng và giờ, chế độ ẩn danh, lọc loại bài, thẻ, trạng thái, phòng và giờ, track, ngôn ngữ nội dung, thời lượng và đăng ký khán giả.
- **Đầu vào:** `event` (bắt buộc, vị trí đầu); `anonymise=False`; `**kwargs` (có thể có `instance`, `initial`).
- **Tác dụng phụ:** đặt `self.event`; đổi `queryset`, `choices`, `initial`, `widget`, `required`, `help_text` của nhiều trường; thêm các trường `room`, `start`, `end` nếu cần; xóa các trường không áp dụng.
- **Quy tắc nghiệp vụ:**
  - **R1.** Điền sẵn phòng và giờ từ lịch:
    - bài đã lưu (không phải đối tượng mới): lấy slot đầu tiên có giờ bắt đầu, thuộc lịch chưa có phiên bản, sắp theo giờ bắt đầu (dòng 323–331);
    - có slot: `initial_slot` gồm phòng, giờ bắt đầu và giờ kết thúc theo múi giờ địa phương (dòng 332–337).
  - **R2.** Chế độ ẩn danh (`anonymise`):
    - bỏ `initial` và `instance` khỏi kwargs. Lấy `anonymised` của bài (dòng 339–342);
    - với mỗi trường trong `_meta.fields`, mã lấy `previous_data.get(key) or getattr(instance, key, None) or ""`: giá trị ẩn danh chỉ được dùng nếu nó truthy. Giá trị ẩn danh falsy như `""`, `False`, `0`, `None` hoặc queryset rỗng sẽ rơi về giá trị gốc rồi đến chuỗi rỗng; đây không phải fallback chỉ theo khóa có tồn tại (dòng 343–348);
    - nếu giá trị cuối cùng có phương thức `all` (quan hệ nhiều-nhiều, như thẻ), lấy toàn bộ bằng `initial[key].all()` (dòng 346–348);
    - đặt `initial` từ kết quả (dòng 349).
  - **R3.** Đảm bảo `initial` là dict, rồi cập nhật bằng `initial_slot` (dòng 350–351). Vì `initial_slot` được lấy từ `instance` ban đầu trước khi chế độ ẩn danh bỏ `instance` khỏi kwargs, phòng và giờ của slot có thể vẫn được ghép vào initial của form ẩn danh.
  - **R4.** Gọi `__init__` của lớp cha với kwargs đã chuẩn bị (dòng 352).
  - **R5.** Trường loại bài: queryset là loại bài của sự kiện (dòng 353–354).
  - **R6.** Thẻ: không có thẻ nào trong sự kiện thì xóa trường. Có thì queryset là thẻ của sự kiện, không bắt buộc (dòng 355–359).
  - **R7.** Trạng thái:
    - bài mới và không ẩn danh: bỏ lựa chọn `DRAFT`, đặt mặc định là `SUBMITTED` (dòng 361–368);
    - còn lại: xóa trường trạng thái (dòng 369–370).
  - **R8.** Phòng, giờ bắt đầu, giờ kết thúc: thêm vào form khi bài mới hoặc bài đã được chấp nhận (dòng 371–393):
    - phòng là lựa chọn các phòng hiển thị được của sự kiện, không bắt buộc, giá trị khởi tạo là phòng từ lịch;
    - giờ bắt đầu và giờ kết thúc là trường ngày giờ không bắt buộc, giá trị khởi tạo từ lịch.
  - **R9.** Trường tóm tắt: hiển thị 2 dòng (dòng 394–395).
  - **R10.** Số lần trình diễn: xóa trường `slot_count` nếu tính năng `present_multiple_times` tắt (dòng 396–397).
  - **R11.** Track: xóa trường nếu sự kiện không có track đang hoạt động. Có thì queryset là track của sự kiện (dòng 398–401).
  - **R12.** Ngôn ngữ nội dung: xóa trường nếu sự kiện chỉ có một ngôn ngữ nội dung. Có nhiều hơn thì lựa chọn là ngôn ngữ nội dung đã đặt tên (dòng 402–406).
  - **R13.** Thời lượng: nếu thời lượng không bắt buộc, có trường loại bài, và loại bài có nhiều hơn một lựa chọn: thêm gợi ý rằng thời lượng mặc định là thời lượng của loại bài (dòng 407–416).
  - **R14.** Gọi `_configure_attendee_signup_required` (dòng 417).
- **Trường hợp biên:**
  - Chế độ ẩn danh: sau khi bỏ `instance`, `self.instance` là đối tượng trống mới. Vì vậy R7 không thêm trạng thái (điều kiện `not anonymise`), và R8 luôn thêm phòng, giờ bắt đầu, giờ kết thúc (vì đối tượng trống có `_state.adding` đúng).
  - Bài đã được chấp nhận hoặc đã xác nhận (trạng thái thuộc `accepted_states`): R8 vẫn thêm phòng và giờ, nhưng R7 xóa trường trạng thái.
  - Bài đã lưu và không ẩn danh, trạng thái không được chấp nhận: không có phòng, giờ bắt đầu, giờ kết thúc trong form.
- **Ghi chú:**
  - Dòng 342: `instance.anonymised` gây lỗi nếu `anonymise=True` mà không có `instance`.
  - Dòng 344–345 không phân biệt giá trị ẩn danh falsy với giá trị thiếu: `""`, `False`, `0` và `None` trong `previous_data` đều bị thay bằng giá trị gốc hoặc chuỗi rỗng.
  - Dòng 323–337 lấy `initial_slot` trước khi xử lý chế độ ẩn danh, nên bài đã có slot vẫn có thể giữ phòng, giờ bắt đầu và giờ kết thúc trong form ẩn danh.
  - Dòng 362: truy cập `self.fields["state"]` không có kiểm tra. Nếu lớp form không có trường `state`, sẽ lỗi `KeyError`.
  - Với chế độ ẩn danh, các trường phòng và giờ hiện ra kể cả khi bài chưa được chấp nhận, vì đối tượng trống luôn coi là mới. Cần xác nhận đây là hành vi mong muốn.
  - Dòng 377 dùng `event.rooms` (tham số) thay vì `self.event`. Hai giá trị này là cùng một sự kiện.

## Đợt 34 — `copy_event_data` (CC 33)

Nguồn mã: `src/pretalx/event/domain/event.py` (repo mchienn/pretalx). `#` là số thứ tự trong `reports/unit_branch_sample_400.csv`. Bản này đã sửa theo kết quả đối chiếu với mã nguồn.

---

### #2 `copy_event_data` — `event/domain/event.py:154-336` (CC 33)

- **Mục đích:** Sao chép cấu hình và dữ liệu từ sự kiện nguồn sang sự kiện đích tại chỗ (ghi đè trên đối tượng đích). Các ngày được dịch chuyển theo độ lệch `date_from`. Cuối cùng gọi `initialise_event` để đảm bảo sự kiện đích đầy đủ.
- **Decorator:** `@scopes_disabled()` (dòng 153). Hàm đọc và ghi dữ liệu của cả sự kiện nguồn và đích, không bị giới hạn theo phạm vi của người dùng.
- **Đầu vào:** `event` (đích); `source` (nguồn); `skip_attributes=None` (tập thuộc tính không sao chép); `teams=()` (các nhóm cần cấp quyền cho sự kiện đích).
- **Đầu ra:** không.
- **Tác dụng phụ:** ghi nhiều bảng: sự kiện, liên kết bổ sung, mẫu thư, loại bài, track, nhóm (giới hạn sự kiện và track), tag, phòng và lịch rảnh, câu hỏi và lựa chọn, thông tin diễn giả, giai đoạn review, hạng mục điểm và điểm, cài đặt, tùy chọn người dùng, CfP. Gửi tín hiệu `event_copy_data` (dòng 326–335). Gọi `initialise_event` (dòng 336).
- **Quy tắc nghiệp vụ:**
  - **R1.** Độ lệch ngày `delta = event.date_from - source.date_from` (dòng 160).
  - **R2.** Danh sách thuộc tính sao chép gồm 14 thuộc tính cố định: ngôn ngữ (`locale`, `locales`), ngôn ngữ nội dung (`content_locales`), màu chính, múi giờ, email, plugin, cờ tính năng, cài đặt hiển thị, cài đặt review, cài đặt mail, cài đặt đăng ký khán giả, nội dung trang chủ, nội dung bài nổi bật. Bỏ các thuộc tính có trong `skip_attributes` (dòng 162–181).
  - **R3.** Gán giá trị từ nguồn cho đích, rồi lưu sự kiện (dòng 182–184).
  - **R4.** Sao chép mọi liên kết bổ sung của nguồn sang đích (dòng 186–189).
  - **R5.** Xóa mọi mẫu thư của đích. Sao chép các mẫu thư của nguồn không phải mẫu tự tạo (`is_auto_created=False`) (dòng 191–195).
  - **R6.** Loại bài: xóa mọi loại bài của đích trừ loại bài mặc định hiện tại. Sao chép từng loại bài của nguồn, lưu bản đồ `pk cũ → loại bài mới`. Nếu loại bài đó là mặc định của nguồn: đặt nó làm mặc định của CfP đích, lưu CfP, và xóa loại bài mặc định cũ của đích bằng `delete(skip_log=True)` (dòng 200–213).
  - **R7.** Track: sao chép mọi track của nguồn, lưu bản đồ `pk cũ → track mới` (dòng 215–221).
  - **R8.** Nhóm được truyền vào: thêm sự kiện đích vào giới hạn sự kiện của nhóm. Giới hạn track của nhóm được ánh xạ sang track mới, bỏ những track không có trong bản đồ (dòng 223–226).
  - **R9.** Tag: sao chép mọi tag của nguồn, lưu bản đồ (dòng 228–234).
  - **R10.** Phòng: chỉ khi đích chưa có phòng nào. Sao chép các phòng hiển thị được của nguồn. Với **mọi** lịch rảnh của phòng, sao chép và dịch chuyển `start` và `end` theo `delta`, không kiểm tra giá trị rỗng (dòng 236–250).
  - **R11.** Câu hỏi: với mỗi câu hỏi của nguồn, lưu lựa chọn, track và loại bài liên kết. Sao chép câu hỏi sang đích, gán lại track và loại bài theo bản đồ, sao chép từng lựa chọn gắn với câu hỏi mới. Lưu bản đồ `pk cũ → câu hỏi mới` (dòng 252–268).
  - **R12.** Thông tin diễn giả: tương tự R11, gán lại track và loại theo bản đồ, lưu bản đồ (dòng 270–280).
  - **R13.** Giai đoạn review: xóa mọi giai đoạn của đích. Sao chép giai đoạn của nguồn với `is_active=False`. Dịch chuyển `start` và `end` theo `delta` chỉ khi giá trị đó có (dòng 282–293).
  - **R14.** Hạng mục điểm: xóa mọi hạng mục của đích. Với mỗi hạng mục nguồn: lưu điểm và track liên kết, sao chép hạng mục, gán track theo bản đồ, sao chép từng điểm gắn với hạng mục mới. Lưu bản đồ `score_category_map` (dòng 295–310).
  - **R15.** Cài đặt sự kiện (hierarkey): sao chép mọi đối tượng cài đặt của nguồn trừ các giá trị dạng `file://`. Xóa bộ nhớ đệm cài đặt của đích (dòng 312–318).
  - **R16.** Tùy chọn người dùng của nguồn: sao chép sang đích (dòng 320–323).
  - **R17.** Sao chép dữ liệu CfP từ nguồn, bỏ các thuộc tính trong `skip_attributes` (dòng 325).
  - **R18.** Gửi tín hiệu `event_copy_data` với `sender=event`, `other=source.slug`, và các bản đồ: câu hỏi, track, loại bài, tag, hạng mục điểm, thông tin diễn giả (dòng 326–335).
  - **R19.** Gọi `initialise_event` cho sự kiện đích (dòng 336).
- **Trường hợp biên:**
  - Phòng: nếu đích đã có phòng, không sao chép phòng và lịch rảnh (R10).
  - Lịch rảnh của phòng được sao chép luôn, và `start`, `end` luôn được cộng `delta`. Không có kiểm tra rỗng ở đây (R10).
  - Giai đoạn review có `start` hoặc `end` rỗng: giá trị rỗng đó được giữ nguyên, không cộng `delta` (R13).
  - Nhóm có giới hạn track không có trong bản đồ: track bị bỏ (R8).
  - Thuộc tính trong `skip_attributes`: không sao chép (R2, R17).
- **Ghi chú:**
  - R6, R11, R12, R14 dùng `track_map[pk]` và `submission_type_map[pk]` không có kiểm tra. Nếu một câu hỏi tham chiếu track hoặc loại bài không được sao chép (dữ liệu không nhất quán), sẽ có `KeyError`.
  - R10 chỉ sao chép phòng hiển thị được. Phòng ẩn của nguồn không được sao chép.
  - R13 xóa mọi giai đoạn review của đích trước khi sao chép, nên dữ liệu review cũ của đích bị mất.
  - Hàm không có `@transaction.atomic` ở chính nó. Luồng tạo sự kiện gọi nó từ `EventWizard.done()` (`orga/views/event.py:740–782`), và hàm `done()` có `@transaction.atomic()`; trong luồng clone, toàn bộ thao tác nằm trong transaction đó.
  - Khi sao chép, hàm lấy instance từ nguồn, sau đó đặt `pk = None`, gán sự kiện đích rồi lưu bản sao. Database nguồn vẫn giữ bản ghi nguồn; tuy nhiên một số instance nguồn trong bộ nhớ có thể bị thay đổi thuộc tính `pk` và `event`, nên không nên mô tả hàm là hoàn toàn không làm thay đổi gì trên mọi instance nguồn trong bộ nhớ.
