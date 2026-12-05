# Kiểm thử hộp trắng (C2) – 400 unit

Mỗi unit có một thư mục riêng trong [`units/`](units/), gồm:

- `README.md`: thông tin unit, mã nguồn, CFG, V(G), danh sách nhánh, bảng test case;
- `test_cases.csv`: bảng test case của unit (mở bằng Excel);
- `chay_test.ps1`: chạy lại đúng các test case của unit và in độ phủ C2 của riêng unit.

Phương pháp, công cụ và lệnh đo lại toàn bộ: [HUONG_DAN_HOP_TRANG.md](HUONG_DAN_HOP_TRANG.md). Bảng gộp cho cả 400 unit: `TONG_HOP_HOP_TRANG_400.csv`, `BANG_TEST_CASE_HOP_TRANG_400.csv`, `DANH_SACH_NHANH_400.csv`.

## Kết quả

- Nhánh C2 đã phủ: **2636/2636 (100.0%)**; 340/340 unit có nhánh được phủ đủ.
- 60 unit coverage.py không ghi nhận nhánh (C2 = N/A); thay bằng bảng điều kiện, 51/60 unit phủ đủ.
- Số test case hộp trắng: **991**.

## Danh sách unit

| Mã | Unit | Tệp nguồn | CC | V(G) | C2 | Số TC |
|---|---|---|---:|---:|---:|---:|
| [U001](units/U001_SpeakerProfileForm.__init__/README.md) | `SpeakerProfileForm.__init__` | `person/interfaces/forms/profile.py:31-150` | 38 | 16 | 30/30 | 5 |
| [U002](units/U002_copy_event_data/README.md) | `copy_event_data` | `event/domain/event.py:154-336` | 33 | 21 | 40/40 | 2 |
| [U003](units/U003_SubmissionOrgaForm.__init__/README.md) | `SubmissionOrgaForm.__init__` | `submission/interfaces/forms/submission.py:320-417` | 30 | 18 | 34/34 | 1 |
| [U004](units/U004_build_widget_data/README.md) | `build_widget_data` | `schedule/interfaces/widget.py:9-145` | 29 | 11 | 20/20 | 2 |
| [U005](units/U005__deserialize_changes/README.md) | `_deserialize_changes` | `schedule/domain/changes.py:63-163` | 28 | 21 | 40/40 | 2 |
| [U006](units/U006_ReviewTable.__init__/README.md) | `ReviewTable.__init__` | `orga/tables/submission.py:606-709` | 27 | 14 | 26/26 | 2 |
| [U007](units/U007_form_media/README.md) | `form_media` | `common/templatetags/form_media.py:33-93` | 26 | 17 | 32/32 | 4 |
| [U008](units/U008_SubmissionContent.form_valid/README.md) | `SubmissionContent.form_valid` | `orga/views/submission.py:675-746` | 26 | 12 | 22/22 | 7 |
| [U009](units/U009_SubmitWizard.dispatch/README.md) | `SubmitWizard.dispatch` | `cfp/views/wizard.py:51-112` | 25 | 12 | 22/22 | 7 |
| [U010](units/U010_change_row/README.md) | `change_row` | `common/templatetags/history.py:64-141` | 25 | 13 | 24/24 | 7 |
| [U011](units/U011_TableExportForm.__init__/README.md) | `TableExportForm.__init__` | `common/forms/exports.py:27-105` | 24 | 8 | 14/14 | 2 |
| [U012](units/U012_bulk_create_drafts/README.md) | `bulk_create_drafts` | `mail/domain/queue.py:62-151` | 24 | 11 | 20/20 | 2 |
| [U013](units/U013_WriteSessionMailForm.clean/README.md) | `WriteSessionMailForm.clean` | `mail/interfaces/forms/compose.py:169-248` | 24 | 13 | 24/24 | 4 |
| [U014](units/U014_ScheduleData.data/README.md) | `ScheduleData.data` | `schedule/interfaces/exporters.py:65-147` | 23 | 12 | 22/22 | 2 |
| [U015](units/U015_nav_typeahead/README.md) | `nav_typeahead` | `orga/views/typeahead.py:84-224` | 22 | 11 | 20/20 | 4 |
| [U016](units/U016_TablePreferencesForm.__init__/README.md) | `TablePreferencesForm.__init__` | `common/forms/tables.py:25-90` | 21 | 8 | 14/14 | 3 |
| [U017](units/U017_render_diff/README.md) | `render_diff` | `common/text/diff.py:88-155` | 20 | 6 | 10/10 | 3 |
| [U018](units/U018_get_mail_context/README.md) | `get_mail_context` | `mail/domain/context.py:85-121` | 20 | 8 | 14/14 | 3 |
| [U019](units/U019_merge_speaker_profiles/README.md) | `merge_speaker_profiles` | `person/domain/profile.py:172-244` | 20 | 15 | 28/28 | 3 |
| [U020](units/U020_draw_grid_for_day/README.md) | `draw_grid_for_day` | `agenda/views/ascii.py:185-234` | 19 | 3 | 4/4 | 2 |
| [U021](units/U021_ApiPermission._has_permission/README.md) | `ApiPermission._has_permission` | `api/permissions.py:29-85` | 19 | 11 | 20/20 | 8 |
| [U022](units/U022_resolve_log_changes/README.md) | `resolve_log_changes` | `common/log.py:193-251` | 19 | 15 | 28/28 | 2 |
| [U023](units/U023_XLSXSerializer.render/README.md) | `XLSXSerializer.render` | `common/tables/export.py:249-331` | 19 | 11 | 20/20 | 1 |
| [U024](units/U024_check_access_permissions/README.md) | `check_access_permissions` | `event/validators/organiser.py:9-74` | 19 | 8 | 14/14 | 4 |
| [U025](units/U025_missing_questions_for_speaker/README.md) | `missing_questions_for_speaker` | `submission/domain/queries/question.py:137-182` | 19 | 9 | 16/16 | 2 |
| [U026](units/U026_InfoStep.done/README.md) | `InfoStep.done` | `cfp/flow/steps.py:218-287` | 18 | 13 | 24/24 | 6 |
| [U027](units/U027_QuestionColumn.value/README.md) | `QuestionColumn.value` | `common/tables/columns.py:527-557` | 18 | 11 | 20/20 | 1 |
| [U028](units/U028_get_talk_warnings/README.md) | `get_talk_warnings` | `schedule/domain/warnings.py:20-135` | 18 | 12 | 22/22 | 4 |
| [U029](units/U029_SubmissionsEditView.form_valid/README.md) | `SubmissionsEditView.form_valid` | `cfp/views/user.py:582-630` | 17 | 6 | 10/10 | 6 |
| [U030](units/U030_TableExportForm._get_columns/README.md) | `TableExportForm._get_columns` | `common/forms/exports.py:139-161` | 17 | 6 | 10/10 | 5 |
| [U031](units/U031_EventMiddleware.__call__/README.md) | `EventMiddleware.__call__` | `common/middleware/event.py:59-112` | 17 | 8 | 14/14 | 6 |
| [U032](units/U032_LogMixin.log_action/README.md) | `LogMixin.log_action` | `common/models/mixins.py:71-120` | 17 | 11 | 20/20 | 8 |
| [U033](units/U033_PretalxTable._apply_ordering/README.md) | `PretalxTable._apply_ordering` | `common/tables/table.py:435-501` | 17 | 12 | 22/22 | 1 |
| [U034](units/U034_etag_cache_page/README.md) | `etag_cache_page` | `common/views/cache.py:87-137` | 17 | 8 | 14/14 | 5 |
| [U035](units/U035_orga_events/README.md) | `orga_events` | `orga/context_processors.py:23-82` | 17 | 7 | 12/12 | 6 |
| [U036](units/U036_ReviewTable._load_all_scores/README.md) | `ReviewTable._load_all_scores` | `orga/tables/submission.py:770-817` | 17 | 9 | 16/16 | 3 |
| [U037](units/U037_SpeakerMergeForm.__init__/README.md) | `SpeakerMergeForm.__init__` | `person/interfaces/forms/profile.py:250-316` | 17 | 7 | 12/12 | 2 |
| [U038](units/U038_Submission.editable/README.md) | `Submission.editable` | `submission/models/submission.py:353-393` | 17 | 6 | 10/10 | 6 |
| [U039](units/U039_talk_card/README.md) | `talk_card` | `agenda/views/ascii.py:41-108` | 16 | 10 | 18/18 | 5 |
| [U040](units/U040_SubmitWizard.done/README.md) | `SubmitWizard.done` | `cfp/views/wizard.py:114-161` | 16 | 9 | 16/16 | 5 |
| [U041](units/U041_ProfilePictureField.clean/README.md) | `ProfilePictureField.clean` | `common/forms/fields.py:291-350` | 16 | 12 | 22/22 | 4 |
| [U042](units/U042_CfPEditorMixin._build_field_data/README.md) | `CfPEditorMixin._build_field_data` | `orga/views/cfp.py:975-1026` | 16 | 8 | 14/14 | 3 |
| [U043](units/U043_FrabJsonExporter._get_data/README.md) | `FrabJsonExporter._get_data` | `schedule/interfaces/exporters.py:199-313` | 16 | 1 | N/A (điều kiện 29/30) | 1 |
| [U044](units/U044_ProfilePictureWidget.get_context/README.md) | `ProfilePictureWidget.get_context` | `common/forms/widgets.py:747-786` | 15 | 5 | 8/8 | 1 |
| [U045](units/U045_activitylog_object_parts/README.md) | `activitylog_object_parts` | `common/log.py:504-560` | 15 | 14 | 26/26 | 1 |
| [U046](units/U046_Command.handle/README.md) | `Command.handle` | `common/management/commands/shell.py:59-141` | 15 | 11 | 18/18 | 6 |
| [U047](units/U047_ActionsColumn.render/README.md) | `ActionsColumn.render` | `common/tables/columns.py:376-418` | 15 | 7 | 12/12 | 3 |
| [U048](units/U048_build_changelog/README.md) | `build_changelog` | `schedule/domain/changelog.py:11-62` | 15 | 7 | 12/12 | 3 |
| [U049](units/U049_set_submission_state/README.md) | `set_submission_state` | `submission/domain/submission.py:190-265` | 15 | 8 | 14/14 | 5 |
| [U050](units/U050_TalkSlotViewSet.get_queryset/README.md) | `TalkSlotViewSet.get_queryset` | `api/views/schedule.py:312-379` | 14 | 10 | 18/18 | 4 |
| [U051](units/U051_get_font_css/README.md) | `get_font_css` | `common/fonts.py:63-101` | 14 | 9 | 16/16 | 4 |
| [U052](units/U052_process_image/README.md) | `process_image` | `common/image.py:124-184` | 14 | 10 | 18/18 | 4 |
| [U053](units/U053_EventDashboardView.get_attention_items/README.md) | `EventDashboardView.get_attention_items` | `orga/views/dashboard.py:205-297` | 14 | 9 | 16/16 | 4 |
| [U054](units/U054_UserSettings.post/README.md) | `UserSettings.post` | `orga/views/person.py:81-128` | 14 | 10 | 18/18 | 10 |
| [U055](units/U055_ReviewDashboard.post/README.md) | `ReviewDashboard.post` | `orga/views/review.py:143-212` | 14 | 10 | 18/18 | 3 |
| [U056](units/U056_calculate_schedule_changes/README.md) | `calculate_schedule_changes` | `schedule/domain/changes.py:166-243` | 14 | 10 | 18/18 | 2 |
| [U057](units/U057__handle_submission_move/README.md) | `_handle_submission_move` | `schedule/domain/changes.py:246-286` | 14 | 4 | 6/6 | 1 |
| [U058](units/U058_apply_uploaded_options/README.md) | `apply_uploaded_options` | `submission/domain/question.py:42-90` | 14 | 10 | 18/18 | 4 |
| [U059](units/U059_draw_dt_line/README.md) | `draw_dt_line` | `agenda/views/ascii.py:127-182` | 13 | 8 | 14/14 | 4 |
| [U060](units/U060_AnswerViewSet.perform_create/README.md) | `AnswerViewSet.perform_create` | `api/views/question.py:285-323` | 13 | 5 | 8/8 | 5 |
| [U061](units/U061_RequestRequire.__init__/README.md) | `RequestRequire.__init__` | `cfp/forms.py:103-158` | 13 | 10 | 18/18 | 2 |
| [U062](units/U062_FormLoggingMixin.form_valid/README.md) | `FormLoggingMixin.form_valid` | `common/views/generic.py:134-168` | 13 | 8 | 14/14 | 5 |
| [U063](units/U063_AsyncFileDownloadMixin._check_task_status/README.md) | `AsyncFileDownloadMixin._check_task_status` | `common/views/mixins.py:587-630` | 13 | 8 | 14/14 | 4 |
| [U064](units/U064_QuestionView.form_valid/README.md) | `QuestionView.form_valid` | `orga/views/cfp.py:415-462` | 13 | 8 | 14/14 | 5 |
| [U065](units/U065_EventDashboardView.get_context_data/README.md) | `EventDashboardView.get_context_data` | `orga/views/dashboard.py:314-466` | 13 | 7 | 12/12 | 4 |
| [U066](units/U066_create_submission/README.md) | `create_submission` | `submission/domain/submission.py:36-103` | 13 | 10 | 18/18 | 3 |
| [U067](units/U067_SubmissionOrgaForm._configure_attendee_signup_required/README.md) | `SubmissionOrgaForm._configure_attendee_signup_required` | `submission/interfaces/forms/submission.py:419-454` | 13 | 5 | 8/8 | 1 |
| [U068](units/U068_Answer.answer_string/README.md) | `Answer.answer_string` | `submission/models/question.py:533-556` | 13 | 9 | 16/16 | 6 |
| [U069](units/U069_ProfileView.post/README.md) | `ProfileView.post` | `cfp/views/user.py:141-199` | 12 | 9 | 16/16 | 8 |
| [U070](units/U070_HierarkeyMixin.save/README.md) | `HierarkeyMixin.save` | `common/forms/mixins.py:113-147` | 12 | 9 | 16/16 | 1 |
| [U071](units/U071_ProfilePictureWidget.picture_options/README.md) | `ProfilePictureWidget.picture_options` | `common/forms/widgets.py:700-745` | 12 | 6 | 10/10 | 2 |
| [U072](units/U072_SessionMiddleware.process_response/README.md) | `SessionMiddleware.process_response` | `common/middleware/domains.py:29-69` | 12 | 6 | 10/10 | 4 |
| [U073](units/U073_LogMixin.get_instance_data/README.md) | `LogMixin.get_instance_data` | `common/models/mixins.py:128-169` | 12 | 6 | 10/10 | 1 |
| [U074](units/U074_XLSXSerializer.format_value/README.md) | `XLSXSerializer.format_value` | `common/tables/export.py:226-247` | 12 | 5 | 8/8 | 1 |
| [U075](units/U075_log_initial/README.md) | `log_initial` | `common/text/console.py:91-136` | 12 | 4 | 6/6 | 2 |
| [U076](units/U076_update_check/README.md) | `update_check` | `common/update_check.py:65-118` | 12 | 6 | 10/10 | 5 |
| [U077](units/U077_save_draft/README.md) | `save_draft` | `mail/domain/queue.py:25-59` | 12 | 9 | 16/16 | 3 |
| [U078](units/U078_resolve_envelope/README.md) | `resolve_envelope` | `mail/domain/smtp.py:102-127` | 12 | 5 | 8/8 | 4 |
| [U079](units/U079_MailSettingsForm.clean/README.md) | `MailSettingsForm.clean` | `mail/interfaces/forms/config.py:92-146` | 12 | 7 | 12/12 | 4 |
| [U080](units/U080_User.get_permissions_for_event/README.md) | `User.get_permissions_for_event` | `person/models/user.py:334-371` | 12 | 6 | 10/10 | 4 |
| [U081](units/U081__serialize_changes/README.md) | `_serialize_changes` | `schedule/domain/changes.py:16-60` | 12 | 4 | 6/6 | 1 |
| [U082](units/U082__overlapping_pks/README.md) | `_overlapping_pks` | `schedule/domain/warnings.py:239-261` | 12 | 10 | 18/18 | 1 |
| [U083](units/U083_available_submission_types_for_submitter/README.md) | `available_submission_types_for_submitter` | `submission/domain/submission.py:685-724` | 12 | 6 | 10/10 | 3 |
| [U084](units/U084_ReviewScoreCategoryForm.clean/README.md) | `ReviewScoreCategoryForm.clean` | `submission/interfaces/forms/review.py:196-219` | 12 | 4 | 6/6 | 2 |
| [U085](units/U085_widget_data/README.md) | `widget_data` | `agenda/views/widget.py:85-127` | 11 | 7 | 12/12 | 6 |
| [U086](units/U086_ReviewViewSet.get_queryset/README.md) | `ReviewViewSet.get_queryset` | `api/views/review.py:109-161` | 11 | 7 | 12/12 | 3 |
| [U087](units/U087_check_system_email/README.md) | `check_system_email` | `common/checks.py:119-158` | 11 | 6 | 10/10 | 3 |
| [U088](units/U088_Command.build_cfp_stage/README.md) | `Command.build_cfp_stage` | `common/management/commands/create_test_event.py:168-229` | 11 | 2 | 2/2 | 1 |
| [U089](units/U089_EventMiddleware._handle_domain/README.md) | `EventMiddleware._handle_domain` | `common/middleware/event.py:186-228` | 11 | 7 | 12/12 | 1 |
| [U090](units/U090_PretalxTable.order_by/README.md) | `PretalxTable.order_by` | `common/tables/table.py:306-335` | 11 | 7 | 12/12 | 1 |
| [U091](units/U091_PretalxTable._set_columns/README.md) | `PretalxTable._set_columns` | `common/tables/table.py:385-413` | 11 | 5 | 8/8 | 1 |
| [U092](units/U092_PretalxTable._merge_ordering/README.md) | `PretalxTable._merge_ordering` | `common/tables/table.py:518-528` | 11 | 3 | 4/4 | 1 |
| [U093](units/U093_PretalxTable.configure/README.md) | `PretalxTable.configure` | `common/tables/table.py:530-578` | 11 | 7 | 12/12 | 1 |
| [U094](units/U094_shortlink_view/README.md) | `shortlink_view` | `common/views/shortlink.py:18-46` | 11 | 10 | 18/18 | 8 |
| [U095](units/U095__scan_markdown_state/README.md) | `_scan_markdown_state` | `mail/domain/preview.py:27-41` | 11 | 9 | 16/16 | 3 |
| [U096](units/U096_send_draft/README.md) | `send_draft` | `mail/domain/send.py:53-108` | 11 | 7 | 12/12 | 5 |
| [U097](units/U097_MailDetailForm.save/README.md) | `MailDetailForm.save` | `mail/interfaces/forms/queued_mail.py:48-76` | 11 | 5 | 8/8 | 2 |
| [U098](units/U098_QuestionView.base_search_url/README.md) | `QuestionView.base_search_url` | `orga/views/cfp.py:362-381` | 11 | 7 | 12/12 | 5 |
| [U099](units/U099_BulkTagging.post/README.md) | `BulkTagging.post` | `orga/views/review.py:409-450` | 11 | 8 | 14/14 | 5 |
| [U100](units/U100_get_all_talk_warnings/README.md) | `get_all_talk_warnings` | `schedule/domain/warnings.py:171-236` | 11 | 7 | 12/12 | 2 |
| [U101](units/U101_get_line_parts/README.md) | `get_line_parts` | `agenda/views/ascii.py:111-124` | 10 | 5 | 8/8 | 4 |
| [U102](units/U102_ScheduleView.get/README.md) | `ScheduleView.get` | `agenda/views/schedule.py:143-172` | 10 | 6 | 10/10 | 5 |
| [U103](units/U103_get_font_definitions/README.md) | `get_font_definitions` | `common/fonts.py:23-60` | 10 | 8 | 14/14 | 1 |
| [U104](units/U104_Command.handle/README.md) | `Command.handle` | `common/management/commands/init.py:56-128` | 10 | 6 | 10/10 | 3 |
| [U105](units/U105_EventPluginSignal._is_active/README.md) | `EventPluginSignal._is_active` | `common/signals.py:40-58` | 10 | 5 | 8/8 | 3 |
| [U106](units/U106_EventForm.__init__/README.md) | `EventForm.__init__` | `event/interfaces/forms/event.py:191-248` | 10 | 5 | 8/8 | 2 |
| [U107](units/U107_PreferencesView.post/README.md) | `PreferencesView.post` | `orga/views/person.py:185-235` | 10 | 8 | 14/14 | 5 |
| [U108](units/U108_questions_for_user/README.md) | `questions_for_user` | `submission/domain/queries/question.py:53-90` | 10 | 7 | 12/12 | 7 |
| [U109](units/U109__resolve_fonts/README.md) | `_resolve_fonts` | `submission/interfaces/cards.py:165-201` | 10 | 8 | 14/14 | 5 |
| [U110](units/U110_QuestionOrgaForm.clean_options/README.md) | `QuestionOrgaForm.clean_options` | `submission/interfaces/forms/question.py:463-482` | 10 | 2 | 2/2 | 2 |
| [U111](units/U111_SubmissionInfoForm._prefill_initial/README.md) | `SubmissionInfoForm._prefill_initial` | `submission/interfaces/forms/submission.py:78-94` | 10 | 4 | 6/6 | 1 |
| [U112](units/U112_AnswerSerializer.validate/README.md) | `AnswerSerializer.validate` | `api/serializers/question.py:274-297` | 9 | 4 | 6/6 | 3 |
| [U113](units/U113_SubmissionSerializer.get_resources/README.md) | `SubmissionSerializer.get_resources` | `api/serializers/submission.py:280-289` | 9 | 3 | 4/4 | 2 |
| [U114](units/U114_generic_event_prefetch/README.md) | `generic_event_prefetch` | `common/domain/queries/log.py:14-45` | 9 | 3 | 4/4 | 1 |
| [U115](units/U115_EnhancedSelectMixin.create_option/README.md) | `EnhancedSelectMixin.create_option` | `common/forms/widgets.py:311-328` | 9 | 5 | 8/8 | 3 |
| [U116](units/U116_settings_snapshot/README.md) | `settings_snapshot` | `common/log.py:152-174` | 9 | 5 | 8/8 | 1 |
| [U117](units/U117_EventMiddleware._select_locale/README.md) | `EventMiddleware._select_locale` | `common/middleware/event.py:269-294` | 9 | 3 | 4/4 | 1 |
| [U118](units/U118_RejectInvalidInputMiddleware.process_request/README.md) | `RejectInvalidInputMiddleware.process_request` | `common/middleware/security.py:31-52` | 9 | 3 | 4/4 | 3 |
| [U119](units/U119_form_errors/README.md) | `form_errors` | `common/templatetags/form_errors.py:28-52` | 9 | 4 | 6/6 | 1 |
| [U120](units/U120_Event.clean/README.md) | `Event.clean` | `event/models/event.py:465-481` | 9 | 4 | 6/6 | 3 |
| [U121](units/U121_filter_recipients/README.md) | `filter_recipients` | `mail/domain/smtp.py:79-99` | 9 | 3 | 4/4 | 1 |
| [U122](units/U122_serialize_slot/README.md) | `serialize_slot` | `orga/views/schedule.py:243-277` | 9 | 2 | 2/2 | 2 |
| [U123](units/U123_QuestionAnswerFilter.filter/README.md) | `QuestionAnswerFilter.filter` | `submission/interfaces/filters.py:120-136` | 9 | 5 | 8/8 | 3 |
| [U124](units/U124_QuestionOrgaForm._get_pending_option_count/README.md) | `QuestionOrgaForm._get_pending_option_count` | `submission/interfaces/forms/question.py:484-496` | 9 | 4 | 6/6 | 4 |
| [U125](units/U125_ReviewScoreCategoryForm.save/README.md) | `ReviewScoreCategoryForm.save` | `submission/interfaces/forms/review.py:221-239` | 9 | 6 | 10/10 | 1 |
| [U126](units/U126_SpeakerSerializer.get_answers/README.md) | `SpeakerSerializer.get_answers` | `api/serializers/speaker.py:67-79` | 8 | 3 | 4/4 | 3 |
| [U127](units/U127_SubmissionViewSet.get_queryset/README.md) | `SubmissionViewSet.get_queryset` | `api/views/submission.py:258-295` | 8 | 7 | 12/12 | 4 |
| [U128](units/U128_CfPFlow.__init__/README.md) | `CfPFlow.__init__` | `cfp/flow/flow.py:45-65` | 8 | 4 | 6/6 | 1 |
| [U129](units/U129_CfPFlow.update_field_config/README.md) | `CfPFlow.update_field_config` | `cfp/flow/flow.py:149-168` | 8 | 6 | 10/10 | 4 |
| [U130](units/U130_LocaleSet.get/README.md) | `LocaleSet.get` | `cfp/views/locale.py:17-42` | 8 | 4 | 6/6 | 4 |
| [U131](units/U131_parse_attributes/README.md) | `parse_attributes` | `common/components.py:91-113` | 8 | 5 | 8/8 | 4 |
| [U132](units/U132_get_language_from_query/README.md) | `get_language_from_query` | `common/middleware/locale.py:22-38` | 8 | 4 | 6/6 | 3 |
| [U133](units/U133__remap_filter/README.md) | `_remap_filter` | `common/receivers.py:65-83` | 8 | 7 | 12/12 | 7 |
| [U134](units/U134_EventPluginSignal.send/README.md) | `EventPluginSignal.send` | `common/signals.py:60-89` | 8 | 6 | 10/10 | 3 |
| [U135](units/U135_CSVSerializer.format_value/README.md) | `CSVSerializer.format_value` | `common/tables/export.py:136-148` | 8 | 6 | 10/10 | 1 |
| [U136](units/U136_QuestionColumnMixin._load_all_answers/README.md) | `QuestionColumnMixin._load_all_answers` | `common/tables/table.py:77-105` | 8 | 3 | 4/4 | 2 |
| [U137](units/U137_PretalxTable.has_event_permission/README.md) | `PretalxTable.has_event_permission` | `common/tables/table.py:163-171` | 8 | 4 | 6/6 | 1 |
| [U138](units/U138_PretalxTable.as_values/README.md) | `PretalxTable.as_values` | `common/tables/table.py:249-258` | 8 | 2 | 2/2 | 1 |
| [U139](units/U139_CRUDView.get_url_pattern/README.md) | `CRUDView.get_url_pattern` | `common/views/generic.py:629-640` | 8 | 1 | N/A (điều kiện 14/14) | 2 |
| [U140](units/U140_post_create_event/README.md) | `post_create_event` | `event/domain/event.py:54-84` | 8 | 8 | 14/14 | 2 |
| [U141](units/U141_EventWizardPluginForm.__init__/README.md) | `EventWizardPluginForm.__init__` | `event/interfaces/forms/event.py:701-735` | 8 | 4 | 6/6 | 1 |
| [U142](units/U142_get_used_placeholders/README.md) | `get_used_placeholders` | `mail/domain/placeholders.py:372-384` | 8 | 6 | 10/10 | 3 |
| [U143](units/U143_CfPEditorMixin._get_ordered_field_keys/README.md) | `CfPEditorMixin._get_ordered_field_keys` | `orga/views/cfp.py:961-973` | 8 | 5 | 8/8 | 1 |
| [U144](units/U144_TalkUpdate.patch/README.md) | `TalkUpdate.patch` | `orga/views/schedule.py:385-415` | 8 | 5 | 8/8 | 5 |
| [U145](units/U145__signup_capacity_warnings/README.md) | `_signup_capacity_warnings` | `schedule/domain/warnings.py:138-168` | 8 | 5 | 8/8 | 4 |
| [U146](units/U146_reorder_speakers/README.md) | `reorder_speakers` | `submission/domain/submission.py:526-550` | 8 | 4 | 6/6 | 1 |
| [U147](units/U147_get_option_count_help_text/README.md) | `get_option_count_help_text` | `submission/validators/question.py:11-28` | 8 | 5 | 8/8 | 5 |
| [U148](units/U148_SpeakerView.get_context_data/README.md) | `SpeakerView.get_context_data` | `agenda/views/speaker.py:72-98` | 7 | 4 | 6/6 | 1 |
| [U149](units/U149_CfPFormMixin._update_cfp_texts/README.md) | `CfPFormMixin._update_cfp_texts` | `cfp/forms.py:77-90` | 7 | 4 | 6/6 | 1 |
| [U150](units/U150_PretalxCeleryExceptionReporter.get_extra_intro/README.md) | `PretalxCeleryExceptionReporter.get_extra_intro` | `common/exceptions.py:89-99` | 7 | 5 | 8/8 | 3 |
| [U151](units/U151_JsonSubfieldMixin.__init__/README.md) | `JsonSubfieldMixin.__init__` | `common/forms/mixins.py:42-56` | 7 | 6 | 10/10 | 3 |
| [U152](units/U152_FunctionOrderMixin.__init__/README.md) | `FunctionOrderMixin.__init__` | `common/tables/columns.py:62-85` | 7 | 7 | 12/12 | 3 |
| [U153](units/U153_TemplateColumn.render/README.md) | `TemplateColumn.render` | `common/tables/columns.py:174-216` | 7 | 6 | 10/10 | 2 |
| [U154](units/U154_ActionsColumn._render_button/README.md) | `ActionsColumn._render_button` | `common/tables/columns.py:330-354` | 7 | 6 | 10/10 | 1 |
| [U155](units/U155_ChoiceFilter._grouped_choices/README.md) | `ChoiceFilter._grouped_choices` | `common/tables/filters.py:311-321` | 7 | 4 | 6/6 | 1 |
| [U156](units/U156_TableFilterSet.values/README.md) | `TableFilterSet.values` | `common/tables/filters.py:507-522` | 7 | 4 | 6/6 | 2 |
| [U157](units/U157_task_cleanup_file/README.md) | `task_cleanup_file` | `common/tasks.py:55-88` | 7 | 5 | 8/8 | 4 |
| [U158](units/U158_datetimerange/README.md) | `datetimerange` | `common/templatetags/datetimerange.py:49-74` | 7 | 4 | 6/6 | 4 |
| [U159](units/U159_daterange_es/README.md) | `daterange_es` | `common/text/daterange.py:37-59` | 7 | 4 | 6/6 | 4 |
| [U160](units/U160_Button.__init__/README.md) | `Button.__init__` | `common/ui.py:23-55` | 7 | 1 | N/A (điều kiện 12/12) | 2 |
| [U161](units/U161_OrgaTableMixin.get_paginate_by/README.md) | `OrgaTableMixin.get_paginate_by` | `common/views/generic.py:672-686` | 7 | 3 | 4/4 | 3 |
| [U162](units/U162_OrgaTableMixin.get_table_pagination/README.md) | `OrgaTableMixin.get_table_pagination` | `common/views/generic.py:712-728` | 7 | 4 | 6/6 | 4 |
| [U163](units/U163_AsyncFileDownloadMixin.handle_async_download/README.md) | `AsyncFileDownloadMixin.handle_async_download` | `common/views/mixins.py:548-566` | 7 | 4 | 6/6 | 3 |
| [U164](units/U164_AsyncTaskProgressMixin._check_task_progress/README.md) | `AsyncTaskProgressMixin._check_task_progress` | `common/views/mixins.py:719-748` | 7 | 6 | 10/10 | 4 |
| [U165](units/U165_custom_domain_points_to_site/README.md) | `custom_domain_points_to_site` | `event/validators/event.py:114-146` | 7 | 4 | 6/6 | 3 |
| [U166](units/U166_ReviewAssignmentForm.__init__/README.md) | `ReviewAssignmentForm.__init__` | `orga/forms/review.py:36-70` | 7 | 4 | 6/6 | 1 |
| [U167](units/U167_AddSpeakerForm.__init__/README.md) | `AddSpeakerForm.__init__` | `orga/forms/submission.py:96-133` | 7 | 4 | 6/6 | 2 |
| [U168](units/U168_AddSpeakerForm._resolve_speaker/README.md) | `AddSpeakerForm._resolve_speaker` | `orga/forms/submission.py:241-257` | 7 | 3 | 4/4 | 3 |
| [U169](units/U169_QuestionView.get_context_data/README.md) | `QuestionView.get_context_data` | `orga/views/cfp.py:383-413` | 7 | 6 | 10/10 | 4 |
| [U170](units/U170_EventLive.post/README.md) | `EventLive.post` | `orga/views/event.py:229-253` | 7 | 5 | 8/8 | 4 |
| [U171](units/U171_BulkReview.post/README.md) | `BulkReview.post` | `orga/views/review.py:342-375` | 7 | 7 | 12/12 | 6 |
| [U172](units/U172_TalkList.post/README.md) | `TalkList.post` | `orga/views/schedule.py:311-338` | 7 | 3 | 4/4 | 2 |
| [U173](units/U173_UserEventPreferences._retrieve_parent/README.md) | `UserEventPreferences._retrieve_parent` | `person/models/preferences.py:46-71` | 7 | 6 | 10/10 | 4 |
| [U174](units/U174_merged_speaker_availabilities/README.md) | `merged_speaker_availabilities` | `schedule/domain/availability.py:24-53` | 7 | 5 | 8/8 | 1 |
| [U175](units/U175_build_slot_vevent/README.md) | `build_slot_vevent` | `schedule/domain/ical.py:25-51` | 7 | 1 | N/A (điều kiện 12/12) | 6 |
| [U176](units/U176_TalkSlot.clean/README.md) | `TalkSlot.clean` | `schedule/models/slot.py:138-154` | 7 | 4 | 6/6 | 2 |
| [U177](units/U177_validate_slot_within_event/README.md) | `validate_slot_within_event` | `schedule/validators/slot.py:8-14` | 7 | 4 | 6/6 | 4 |
| [U178](units/U178_InfoForm.clean_additional_speaker/README.md) | `InfoForm.clean_additional_speaker` | `submission/interfaces/forms/submission.py:284-308` | 7 | 4 | 6/6 | 1 |
| [U179](units/U179_SpeakerOrgaSerializer.__init__/README.md) | `SpeakerOrgaSerializer.__init__` | `api/serializers/speaker.py:115-124` | 6 | 6 | 10/10 | 4 |
| [U180](units/U180_SubmissionSerializer.get_tags/README.md) | `SubmissionSerializer.get_tags` | `api/serializers/submission.py:269-277` | 6 | 3 | 4/4 | 2 |
| [U181](units/U181_FeedbackViewSet.get_queryset/README.md) | `FeedbackViewSet.get_queryset` | `api/views/feedback.py:72-91` | 6 | 5 | 8/8 | 3 |
| [U182](units/U182_RequestRequire.get_help_text/README.md) | `RequestRequire.get_help_text` | `cfp/forms.py:161-181` | 6 | 2 | 2/2 | 2 |
| [U183](units/U183_RequestRequire.validate_tag_count/README.md) | `RequestRequire.validate_tag_count` | `cfp/forms.py:218-225` | 6 | 2 | 2/2 | 1 |
| [U184](units/U184_TableExportForm._get_ordering/README.md) | `TableExportForm._get_ordering` | `common/forms/exports.py:163-170` | 6 | 3 | 4/4 | 3 |
| [U185](units/U185_LogMixin.delete/README.md) | `LogMixin.delete` | `common/models/mixins.py:181-192` | 6 | 2 | 2/2 | 2 |
| [U186](units/U186_PretalxTable._validate_ordering/README.md) | `PretalxTable._validate_ordering` | `common/tables/table.py:422-433` | 6 | 4 | 6/6 | 1 |
| [U187](units/U187_validate_key/README.md) | `validate_key` | `common/text/css.py:112-130` | 6 | 5 | 8/8 | 4 |
| [U188](units/U188_validate_attendee_signup_settings/README.md) | `validate_attendee_signup_settings` | `event/validators/event.py:26-39` | 6 | 5 | 8/8 | 3 |
| [U189](units/U189_assert_rendered/README.md) | `assert_rendered` | `mail/domain/render.py:24-42` | 6 | 4 | 6/6 | 2 |
| [U190](units/U190_HtmlExportDownloadView.get/README.md) | `HtmlExportDownloadView.get` | `orga/views/exports.py:368-376` | 6 | 4 | 6/6 | 4 |
| [U191](units/U191_create_speaker_profile/README.md) | `create_speaker_profile` | `person/domain/profile.py:21-41` | 6 | 2 | 2/2 | 2 |
| [U192](units/U192_shred_user/README.md) | `shred_user` | `person/domain/user.py:105-131` | 6 | 3 | 4/4 | 2 |
| [U193](units/U193_get_client_ip/README.md) | `get_client_ip` | `person/interfaces/forms/auth.py:41-58` | 6 | 4 | 6/6 | 4 |
| [U194](units/U194_update_review_phase/README.md) | `update_review_phase` | `submission/domain/review.py:94-112` | 6 | 4 | 6/6 | 3 |
| [U195](units/U195_QuestionsForm.save/README.md) | `QuestionsForm.save` | `submission/interfaces/forms/question.py:361-389` | 6 | 3 | 4/4 | 2 |
| [U196](units/U196_SubmissionInfoForm._configure_submission_types/README.md) | `SubmissionInfoForm._configure_submission_types` | `submission/interfaces/forms/submission.py:139-156` | 6 | 4 | 6/6 | 1 |
| [U197](units/U197_SubmissionOrgaForm.clean/README.md) | `SubmissionOrgaForm.clean` | `submission/interfaces/forms/submission.py:474-499` | 6 | 3 | 4/4 | 1 |
| [U198](units/U198_Submission.active_resources/README.md) | `Submission.active_resources` | `submission/models/submission.py:636-643` | 6 | 1 | N/A (điều kiện 8/8) | 1 |
| [U199](units/U199_Submission.requires_signup/README.md) | `Submission.requires_signup` | `submission/models/submission.py:684-694` | 6 | 4 | 6/6 | 4 |
| [U200](units/U200_validate_option_count/README.md) | `validate_option_count` | `submission/validators/question.py:31-38` | 6 | 2 | 2/2 | 2 |
| [U201](units/U201_event_talk_urls/README.md) | `event_talk_urls` | `agenda/html_export.py:83-90` | 5 | 4 | 6/6 | 1 |
| [U202](units/U202_ProfileStep.set_data/README.md) | `ProfileStep.set_data` | `cfp/flow/steps.py:427-438` | 5 | 3 | 4/4 | 3 |
| [U203](units/U203_RequestRequire.validate_field_length/README.md) | `RequestRequire.validate_field_length` | `cfp/forms.py:184-195` | 5 | 2 | 2/2 | 2 |
| [U204](units/U204_I18nLabelMixin.id_for_label/README.md) | `I18nLabelMixin.id_for_label` | `common/forms/widgets.py:230-241` | 5 | 2 | 2/2 | 2 |
| [U205](units/U205_TableExport.config/README.md) | `TableExport.config` | `common/models/exports.py:65-73` | 5 | 1 | N/A (điều kiện 8/8) | 2 |
| [U206](units/U206_StaleTolerantGenericForeignKeyDescriptor.__get__/README.md) | `StaleTolerantGenericForeignKeyDescriptor.__get__` | `common/models/fields.py:44-54` | 5 | 3 | 4/4 | 3 |
| [U207](units/U207_filters_to_querydict/README.md) | `filters_to_querydict` | `common/tables/export.py:366-373` | 5 | 3 | 4/4 | 1 |
| [U208](units/U208_PretalxTable._reflect_data_ordering/README.md) | `PretalxTable._reflect_data_ordering` | `common/tables/table.py:277-288` | 5 | 2 | 2/2 | 1 |
| [U209](units/U209_PretalxTable._is_model_field/README.md) | `PretalxTable._is_model_field` | `common/tables/table.py:503-512` | 5 | 2 | 2/2 | 1 |
| [U210](units/U210_task_process_image/README.md) | `task_process_image` | `common/tasks.py:18-30` | 5 | 2 | 2/2 | 2 |
| [U211](units/U211_apply_date_edit/README.md) | `apply_date_edit` | `event/domain/event.py:361-391` | 5 | 4 | 6/6 | 3 |
| [U212](units/U212_user_teams_in_organiser/README.md) | `user_teams_in_organiser` | `event/domain/queries/team.py:54-67` | 5 | 1 | N/A (điều kiện 8/8) | 1 |
| [U213](units/U213_can_view_speaker_names/README.md) | `can_view_speaker_names` | `orga/rules.py:8-18` | 5 | 2 | 2/2 | 2 |
| [U214](units/U214_QuestionView.order_handler/README.md) | `QuestionView.order_handler` | `orga/views/cfp.py:261-277` | 5 | 5 | 8/8 | 5 |
| [U215](units/U215_ReviewSubmission.form_valid/README.md) | `ReviewSubmission.form_valid` | `orga/views/review.py:679-691` | 5 | 4 | 6/6 | 4 |
| [U216](units/U216_ReviewSubmission.post/README.md) | `ReviewSubmission.post` | `orga/views/review.py:693-706` | 5 | 3 | 4/4 | 3 |
| [U217](units/U217_ScheduleAvailabilities.get/README.md) | `ScheduleAvailabilities.get` | `orga/views/schedule.py:358-371` | 5 | 1 | N/A (điều kiện 8/8) | 1 |
| [U218](units/U218_SubmissionContent._formset/README.md) | `SubmissionContent._formset` | `orga/views/submission.py:576-596` | 5 | 2 | 2/2 | 2 |
| [U219](units/U219_SpeakerLoginInfoForm.clean/README.md) | `SpeakerLoginInfoForm.clean` | `person/interfaces/forms/auth.py:185-200` | 5 | 2 | 2/2 | 2 |
| [U220](units/U220_search_submissions/README.md) | `search_submissions` | `submission/domain/queries/submission.py:91-116` | 5 | 5 | 8/8 | 3 |
| [U221](units/U221_ReviewForm.clean/README.md) | `ReviewForm.clean` | `submission/interfaces/forms/review.py:328-345` | 5 | 4 | 6/6 | 1 |
| [U222](units/U222_validate_resource_link_xor_file/README.md) | `validate_resource_link_xor_file` | `submission/validators/resource.py:8-14` | 5 | 3 | 4/4 | 3 |
| [U223](units/U223_validate_unique_track_name/README.md) | `validate_unique_track_name` | `submission/validators/track.py:8-19` | 5 | 3 | 4/4 | 3 |
| [U224](units/U224_is_agenda_visible/README.md) | `is_agenda_visible` | `agenda/rules.py:39-46` | 4 | 1 | N/A (điều kiện 6/6) | 4 |
| [U225](units/U225_ScheduleMixin.get_object/README.md) | `ScheduleMixin.get_object` | `agenda/views/schedule.py:59-72` | 4 | 3 | 4/4 | 2 |
| [U226](units/U226_TiebreakerOrderingFilter.get_ordering/README.md) | `TiebreakerOrderingFilter.get_ordering` | `api/filters/ordering.py:11-18` | 4 | 2 | 2/2 | 2 |
| [U227](units/U227_InfoStep.get_form_initial/README.md) | `InfoStep.get_form_initial` | `cfp/flow/steps.py:65-75` | 4 | 4 | 6/6 | 2 |
| [U228](units/U228_AvailabilitiesField._parse_availabilities_json/README.md) | `AvailabilitiesField._parse_availabilities_json` | `common/forms/fields.py:574-598` | 4 | 3 | 4/4 | 3 |
| [U229](units/U229_JsonSubfieldMixin._apply_json_subfields/README.md) | `JsonSubfieldMixin._apply_json_subfields` | `common/forms/mixins.py:58-67` | 4 | 3 | 4/4 | 1 |
| [U230](units/U230_TablePreferencesForm._is_configurable/README.md) | `TablePreferencesForm._is_configurable` | `common/forms/tables.py:92-99` | 4 | 3 | 4/4 | 1 |
| [U231](units/U231_settings_keys/README.md) | `settings_keys` | `common/log.py:96-106` | 4 | 2 | 2/2 | 1 |
| [U232](units/U232_drop_sensitive_keys/README.md) | `drop_sensitive_keys` | `common/models/mixins.py:29-36` | 4 | 2 | 2/2 | 1 |
| [U233](units/U233_PretalxTable.export_columns/README.md) | `PretalxTable.export_columns` | `common/tables/table.py:241-247` | 4 | 1 | N/A (điều kiện 6/6) | 1 |
| [U234](units/U234_PretalxTable.current_ordering/README.md) | `PretalxTable.current_ordering` | `common/tables/table.py:362-371` | 4 | 4 | 6/6 | 1 |
| [U235](units/U235_task_generate_thumbnails/README.md) | `task_generate_thumbnails` | `common/tasks.py:34-51` | 4 | 3 | 4/4 | 2 |
| [U236](units/U236_times/README.md) | `times` | `common/templatetags/times.py:11-20` | 4 | 4 | 6/6 | 4 |
| [U237](units/U237_detect_markdown/README.md) | `detect_markdown` | `common/text/diff.py:32-36` | 4 | 2 | 2/2 | 1 |
| [U238](units/U238_CRUDView.get_success_url/README.md) | `CRUDView.get_success_url` | `common/views/generic.py:455-460` | 4 | 3 | 4/4 | 3 |
| [U239](units/U239_GenericVerifyView.render_result/README.md) | `GenericVerifyView.render_result` | `common/views/verification.py:131-138` | 4 | 2 | 2/2 | 2 |
| [U240](units/U240_build_session_mail_task_data/README.md) | `build_session_mail_task_data` | `mail/domain/compose.py:37-51` | 4 | 4 | 6/6 | 1 |
| [U241](units/U241_MailContext.render_placeholder/README.md) | `MailContext.render_placeholder` | `mail/domain/context.py:54-67` | 4 | 2 | 2/2 | 1 |
| [U242](units/U242__validate_safe_extra_context/README.md) | `_validate_safe_extra_context` | `mail/domain/context.py:124-139` | 4 | 4 | 6/6 | 2 |
| [U243](units/U243_mail_backend_for_event/README.md) | `mail_backend_for_event` | `mail/domain/smtp.py:39-57` | 4 | 2 | 2/2 | 2 |
| [U244](units/U244_MailTemplateForm.__init__/README.md) | `MailTemplateForm.__init__` | `mail/interfaces/forms/template.py:19-29` | 4 | 3 | 4/4 | 3 |
| [U245](units/U245_task_create_mails_for_template/README.md) | `task_create_mails_for_template` | `mail/tasks.py:148-177` | 4 | 3 | 4/4 | 2 |
| [U246](units/U246_SubmissionValuesMixin.get_filter_options/README.md) | `SubmissionValuesMixin.get_filter_options` | `orga/tables/submission.py:178-183` | 4 | 2 | 2/2 | 2 |
| [U247](units/U247_ReviewTable.get_can_see_all_reviews/README.md) | `ReviewTable.get_can_see_all_reviews` | `orga/tables/submission.py:712-715` | 4 | 2 | 2/2 | 2 |
| [U248](units/U248_get_field_label/README.md) | `get_field_label` | `orga/views/cfp.py:839-847` | 4 | 2 | 2/2 | 1 |
| [U249](units/U249_MailDetail.form_valid/README.md) | `MailDetail.form_valid` | `orga/views/mails.py:329-348` | 4 | 4 | 6/6 | 3 |
| [U250](units/U250_Anonymise.form_valid/README.md) | `Anonymise.form_valid` | `orga/views/submission.py:888-897` | 4 | 3 | 4/4 | 2 |
| [U251](units/U251_is_only_reviewer/README.md) | `is_only_reviewer` | `person/rules.py:29-35` | 4 | 2 | 2/2 | 2 |
| [U252](units/U252_is_deletable_speaker_profile/README.md) | `is_deletable_speaker_profile` | `person/rules.py:45-55` | 4 | 4 | 6/6 | 4 |
| [U253](units/U253_Availability.union/README.md) | `Availability.union` | `schedule/models/availability.py:144-161` | 4 | 4 | 6/6 | 2 |
| [U254](units/U254_set_pending_state/README.md) | `set_pending_state` | `submission/domain/submission.py:407-419` | 4 | 3 | 4/4 | 1 |
| [U255](units/U255_SubmissionCard.draw/README.md) | `SubmissionCard.draw` | `submission/interfaces/cards.py:107-162` | 4 | 3 | 4/4 | 2 |
| [U256](units/U256__build_datetime/README.md) | `_build_datetime` | `submission/interfaces/forms/question.py:193-210` | 4 | 3 | 4/4 | 2 |
| [U257](units/U257_version_prefix/README.md) | `version_prefix` | `agenda/views/widget.py:65-71` | 3 | 2 | 2/2 | 2 |
| [U258](units/U258_AnswerCreateSerializer.__init__/README.md) | `AnswerCreateSerializer.__init__` | `api/serializers/question.py:338-353` | 3 | 2 | 2/2 | 2 |
| [U259](units/U259_TalkSlotOrgaSerializer.validate_description/README.md) | `TalkSlotOrgaSerializer.validate_description` | `api/serializers/schedule.py:136-141` | 3 | 2 | 2/2 | 2 |
| [U260](units/U260_QuestionViewSet.icon/README.md) | `QuestionViewSet.icon` | `api/views/question.py:138-146` | 3 | 2 | 2/2 | 2 |
| [U261](units/U261_RoomViewSet.get_unversioned_serializer_class/README.md) | `RoomViewSet.get_unversioned_serializer_class` | `api/views/room.py:62-65` | 3 | 2 | 2/2 | 2 |
| [U262](units/U262_TemplateFlowStep.get_context_data/README.md) | `TemplateFlowStep.get_context_data` | `cfp/flow/base.py:113-126` | 3 | 1 | N/A (điều kiện 4/4) | 1 |
| [U263](units/U263_ProfileView.profile_form/README.md) | `ProfileView.profile_form` | `cfp/views/user.py:103-115` | 3 | 1 | N/A (điều kiện 4/4) | 2 |
| [U264](units/U264_SubmissionConfirmView.dispatch/README.md) | `SubmissionConfirmView.dispatch` | `cfp/views/user.py:336-343` | 3 | 3 | 4/4 | 3 |
| [U265](units/U265_SubmissionsEditView.signup_enabled/README.md) | `SubmissionsEditView.signup_enabled` | `cfp/views/user.py:499-504` | 3 | 1 | N/A (điều kiện 4/4) | 3 |
| [U266](units/U266_check_admin_email/README.md) | `check_admin_email` | `common/checks.py:103-115` | 3 | 3 | 4/4 | 3 |
| [U267](units/U267_check_pillow_webp/README.md) | `check_pillow_webp` | `common/checks.py:247-266` | 3 | 2 | 2/2 | 2 |
| [U268](units/U268_PretalxAdminEmailHandler.emit/README.md) | `PretalxAdminEmailHandler.emit` | `common/exceptions.py:110-114` | 3 | 2 | 2/2 | 2 |
| [U269](units/U269_CssField.has_changed/README.md) | `CssField.has_changed` | `common/forms/fields.py:238-242` | 3 | 2 | 2/2 | 2 |
| [U270](units/U270_DateTimeField.to_python/README.md) | `DateTimeField.to_python` | `common/forms/fields.py:377-386` | 3 | 2 | 2/2 | 1 |
| [U271](units/U271_add_attribute/README.md) | `add_attribute` | `common/forms/widgets.py:28-33` | 3 | 1 | N/A (điều kiện 4/4) | 1 |
| [U272](units/U272_Command.build_room/README.md) | `Command.build_room` | `common/management/commands/create_test_event.py:134-144` | 3 | 1 | N/A (điều kiện 4/4) | 1 |
| [U273](units/U273__score_prefix/README.md) | `_score_prefix` | `common/receivers.py:29-33` | 3 | 3 | 4/4 | 2 |
| [U274](units/U274_generate_script_tag/README.md) | `generate_script_tag` | `common/templatetags/vite.py:27-33` | 3 | 2 | 2/2 | 2 |
| [U275](units/U275_get_database_info/README.md) | `get_database_info` | `common/update_check.py:35-46` | 3 | 1 | N/A (điều kiện 3/4) | 2 |
| [U276](units/U276_error_view/README.md) | `error_view` | `common/views/errors.py:106-123` | 3 | 3 | 4/4 | 1 |
| [U277](units/U277_OrgaTableMixin.get_queryset/README.md) | `OrgaTableMixin.get_queryset` | `common/views/generic.py:662-670` | 3 | 2 | 2/2 | 2 |
| [U278](units/U278_ActionConfirmMixin.action_back_url/README.md) | `ActionConfirmMixin.action_back_url` | `common/views/mixins.py:435-441` | 3 | 3 | 4/4 | 1 |
| [U279](units/U279_ActionConfirmMixin.get_context_data/README.md) | `ActionConfirmMixin.get_context_data` | `common/views/mixins.py:449-458` | 3 | 2 | 2/2 | 1 |
| [U280](units/U280_LargeResultSetPaginator.page/README.md) | `LargeResultSetPaginator.page` | `common/views/pagination.py:56-63` | 3 | 2 | 2/2 | 2 |
| [U281](units/U281__is_samesite_referer/README.md) | `_is_samesite_referer` | `common/views/redirect.py:17-28` | 3 | 3 | 4/4 | 3 |
| [U282](units/U282_EventWizardOrganiserForm.submitted_organiser/README.md) | `EventWizardOrganiserForm.submitted_organiser` | `event/interfaces/forms/event.py:504-512` | 3 | 2 | 2/2 | 1 |
| [U283](units/U283_can_change_any_organiser_settings/README.md) | `can_change_any_organiser_settings` | `event/rules.py:67-70` | 3 | 1 | N/A (điều kiện 4/4) | 2 |
| [U284](units/U284_render_to_mail/README.md) | `render_to_mail` | `mail/domain/render.py:61-102` | 3 | 1 | N/A (điều kiện 3/4) | 2 |
| [U285](units/U285_MailSettingsForm.__init__/README.md) | `MailSettingsForm.__init__` | `mail/interfaces/forms/config.py:86-90` | 3 | 2 | 2/2 | 2 |
| [U286](units/U286_SubmissionValuesMixin._anonymisable/README.md) | `SubmissionValuesMixin._anonymisable` | `orga/tables/submission.py:131-134` | 3 | 2 | 2/2 | 2 |
| [U287](units/U287_TestMailView.post/README.md) | `TestMailView.post` | `orga/views/admin.py:69-106` | 3 | 2 | 2/2 | 2 |
| [U288](units/U288_VerifyView.get_success_url/README.md) | `VerifyView.get_success_url` | `orga/views/auth.py:83-87` | 3 | 2 | 2/2 | 2 |
| [U289](units/U289_QuestionView.get_generic_title/README.md) | `QuestionView.get_generic_title` | `orga/views/cfp.py:279-287` | 3 | 3 | 4/4 | 3 |
| [U290](units/U290_TeamMemberDelete.post/README.md) | `TeamMemberDelete.post` | `orga/views/organiser.py:289-304` | 3 | 2 | 2/2 | 1 |
| [U291](units/U291_OrganiserDetail.get_context_data/README.md) | `OrganiserDetail.get_context_data` | `orga/views/organiser.py:336-343` | 3 | 2 | 2/2 | 2 |
| [U292](units/U292_ReviewSubmission.qform/README.md) | `ReviewSubmission.qform` | `orga/views/review.py:622-631` | 3 | 1 | N/A (điều kiện 4/4) | 2 |
| [U293](units/U293_ReviewAssignment.form_type/README.md) | `ReviewAssignment.form_type` | `orga/views/review.py:823-827` | 3 | 2 | 2/2 | 2 |
| [U294](units/U294_RoomHide.perform_action/README.md) | `RoomHide.perform_action` | `orga/views/schedule.py:550-558` | 3 | 1 | N/A (điều kiện 1/2) | 1 |
| [U295](units/U295_SpeakerCreate.form_valid/README.md) | `SpeakerCreate.form_valid` | `orga/views/speaker.py:81-91` | 3 | 2 | 2/2 | 2 |
| [U296](units/U296_SubmissionDelete.action_text/README.md) | `SubmissionDelete.action_text` | `orga/views/submission.py:337-346` | 3 | 2 | 2/2 | 2 |
| [U297](units/U297_SubmissionSpeakersReorder.post/README.md) | `SubmissionSpeakersReorder.post` | `orga/views/submission.py:421-431` | 3 | 2 | 2/2 | 2 |
| [U298](units/U298_set_verification_state/README.md) | `set_verification_state` | `person/domain/verification.py:304-321` | 3 | 3 | 4/4 | 3 |
| [U299](units/U299_UserForm._increment_rate_limit/README.md) | `UserForm._increment_rate_limit` | `person/interfaces/forms/auth.py:348-353` | 3 | 2 | 2/2 | 2 |
| [U300](units/U300_UserForm._clean_register/README.md) | `UserForm._clean_register` | `person/interfaces/forms/auth.py:377-397` | 3 | 2 | 2/2 | 2 |
| [U301](units/U301_SpeakerAvailabilityForm.save/README.md) | `SpeakerAvailabilityForm.save` | `person/interfaces/forms/profile.py:200-209` | 3 | 2 | 2/2 | 2 |
| [U302](units/U302_get_full_notifications/README.md) | `get_full_notifications` | `schedule/domain/notifications.py:37-48` | 3 | 2 | 2/2 | 2 |
| [U303](units/U303_TalkSlot.signup_status/README.md) | `TalkSlot.signup_status` | `schedule/models/slot.py:201-206` | 3 | 3 | 4/4 | 1 |
| [U304](units/U304_redeem_access_code/README.md) | `redeem_access_code` | `submission/domain/access_code.py:24-36` | 3 | 2 | 2/2 | 2 |
| [U305](units/U305_submission_state_facets/README.md) | `submission_state_facets` | `submission/domain/queries/submission.py:196-215` | 3 | 2 | 2/2 | 1 |
| [U306](units/U306_SubmitterAccessCodeForm.__init__/README.md) | `SubmitterAccessCodeForm.__init__` | `submission/interfaces/forms/access_code.py:17-30` | 3 | 3 | 4/4 | 2 |
| [U307](units/U307__build_boolean/README.md) | `_build_boolean` | `submission/interfaces/forms/question.py:70-78` | 3 | 1 | N/A (điều kiện 4/4) | 2 |
| [U308](units/U308_ReviewScoreCategory.clean/README.md) | `ReviewScoreCategory.clean` | `submission/models/review.py:60-65` | 3 | 2 | 2/2 | 2 |
| [U309](units/U309_Submission.integer_uuid/README.md) | `Submission.integer_uuid` | `submission/models/submission.py:508-529` | 3 | 2 | 2/2 | 1 |
| [U310](units/U310_validate_speakers_within_limit/README.md) | `validate_speakers_within_limit` | `submission/validators/speaker.py:11-35` | 3 | 3 | 4/4 | 2 |
| [U311](units/U311_event_uses_feedback/README.md) | `event_uses_feedback` | `agenda/rules.py:88-90` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U312](units/U312_draw_ascii_schedule/README.md) | `draw_ascii_schedule` | `agenda/views/ascii.py:249-252` | 2 | 2 | 2/2 | 2 |
| [U313](units/U313_SignupMixin.dispatch/README.md) | `SignupMixin.dispatch` | `agenda/views/talk.py:319-326` | 2 | 2 | 2/2 | 2 |
| [U314](units/U314_FeedbackWriteSerializer.__init__/README.md) | `FeedbackWriteSerializer.__init__` | `api/serializers/feedback.py:26-30` | 2 | 2 | 2/2 | 2 |
| [U315](units/U315_MailTemplateSerializer.validate_subject/README.md) | `MailTemplateSerializer.validate_subject` | `api/serializers/mail.py:22-25` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U316](units/U316_AnswerOptionViewSet.get_queryset/README.md) | `AnswerOptionViewSet.get_queryset` | `api/views/question.py:184-194` | 2 | 2 | 2/2 | 1 |
| [U317](units/U317_AnswerOptionViewSet.get_unversioned_serializer_class/README.md) | `AnswerOptionViewSet.get_unversioned_serializer_class` | `api/views/question.py:196-199` | 2 | 2 | 2/2 | 1 |
| [U318](units/U318_ScheduleViewSet.release/README.md) | `ScheduleViewSet.release` | `api/views/schedule.py:174-198` | 2 | 1 | N/A (điều kiện 1/2) | 1 |
| [U319](units/U319_SpeakerViewSet.can_change_submissions/README.md) | `SpeakerViewSet.can_change_submissions` | `api/views/speaker.py:95-98` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U320](units/U320_SpeakerViewSet.get_serializer_context/README.md) | `SpeakerViewSet.get_serializer_context` | `api/views/speaker.py:117-130` | 2 | 2 | 2/2 | 2 |
| [U321](units/U321_TeamViewSet.invite/README.md) | `TeamViewSet.invite` | `api/views/team.py:107-121` | 2 | 1 | N/A (điều kiện 1/2) | 1 |
| [U322](units/U322_EventStartpage.access_code/README.md) | `EventStartpage.access_code` | `cfp/views/event.py:51-56` | 2 | 2 | 2/2 | 2 |
| [U323](units/U323_DeleteAccountView.post/README.md) | `DeleteAccountView.post` | `cfp/views/user.py:635-642` | 2 | 2 | 2/2 | 2 |
| [U324](units/U324_ImageField.validate/README.md) | `ImageField.validate` | `common/forms/fields.py:181-185` | 2 | 2 | 2/2 | 1 |
| [U325](units/U325_CssField.clean/README.md) | `CssField.clean` | `common/forms/fields.py:214-220` | 2 | 2 | 2/2 | 1 |
| [U326](units/U326__save_image_as_webp/README.md) | `_save_image_as_webp` | `common/image.py:76-103` | 2 | 2 | 2/2 | 2 |
| [U327](units/U327_get_thumbnail_field_name/README.md) | `get_thumbnail_field_name` | `common/image.py:187-191` | 2 | 2 | 2/2 | 1 |
| [U328](units/U328_SessionValidityMiddleware.__call__/README.md) | `SessionValidityMiddleware.__call__` | `common/middleware/security.py:64-65` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U329](units/U329_SessionValidityMiddleware.login_url/README.md) | `SessionValidityMiddleware.login_url` | `common/middleware/security.py:95-97` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U330](units/U330_CachedFile.session_key_for_request/README.md) | `CachedFile.session_key_for_request` | `common/models/file.py:44-46` | 2 | 2 | 2/2 | 2 |
| [U331](units/U331_ActivityLog.json_data/README.md) | `ActivityLog.json_data` | `common/models/log.py:62-64` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U332](units/U332_ColourColumn.value/README.md) | `ColourColumn.value` | `common/tables/columns.py:145-148` | 2 | 2 | 2/2 | 1 |
| [U333](units/U333_QuestionColumn.apply_custom_ordering/README.md) | `QuestionColumn.apply_custom_ordering` | `common/tables/columns.py:497-507` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U334](units/U334_TableSerializer.__init__/README.md) | `TableSerializer.__init__` | `common/tables/export.py:47-49` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U335](units/U335_render_export/README.md) | `render_export` | `common/tables/export.py:414-421` | 2 | 2 | 2/2 | 2 |
| [U336](units/U336_TableFilter.field/README.md) | `TableFilter.field` | `common/tables/filters.py:125-126` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U337](units/U337_TableFilter.template_name/README.md) | `TableFilter.template_name` | `common/tables/filters.py:133-135` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U338](units/U338_BooleanFilter.get_pills/README.md) | `BooleanFilter.get_pills` | `common/tables/filters.py:403-404` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U339](units/U339_TableFilterSet.filtered_count/README.md) | `TableFilterSet.filtered_count` | `common/tables/filters.py:602-605` | 2 | 2 | 2/2 | 2 |
| [U340](units/U340_title_segment/README.md) | `title_segment` | `common/templatetags/page_title.py:10-13` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U341](units/U341_render_markdown_plaintext/README.md) | `render_markdown_plaintext` | `common/templatetags/rich_text.py:377-382` | 2 | 2 | 2/2 | 2 |
| [U342](units/U342__channel_luminance/README.md) | `_channel_luminance` | `common/ui.py:112-113` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U343](units/U343_CreateOrUpdateView.get_log_action/README.md) | `CreateOrUpdateView.get_log_action` | `common/views/generic.py:190-191` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U344](units/U344_CRUDView.permission_object/README.md) | `CRUDView.permission_object` | `common/views/generic.py:520-523` | 2 | 2 | 2/2 | 2 |
| [U345](units/U345_CRUDView.get_back_button/README.md) | `CRUDView.get_back_button` | `common/views/generic.py:540-541` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U346](units/U346_OrgaTableMixin._clamp_page_size/README.md) | `OrgaTableMixin._clamp_page_size` | `common/views/generic.py:688-693` | 2 | 2 | 2/2 | 2 |
| [U347](units/U347_OrgaTableMixin.get_table_kwargs/README.md) | `OrgaTableMixin.get_table_kwargs` | `common/views/generic.py:704-710` | 2 | 2 | 2/2 | 2 |
| [U348](units/U348_Filterable.filterset/README.md) | `Filterable.filterset` | `common/views/mixins.py:84-94` | 2 | 2 | 2/2 | 2 |
| [U349](units/U349_EventForm._init_attendee_signup_fields/README.md) | `EventForm._init_attendee_signup_fields` | `event/interfaces/forms/event.py:250-268` | 2 | 2 | 2/2 | 2 |
| [U350](units/U350_BaseEventExtraLinkFormSet.save_new/README.md) | `BaseEventExtraLinkFormSet.save_new` | `event/interfaces/forms/event.py:429-434` | 2 | 2 | 2/2 | 1 |
| [U351](units/U351_TrustedPlainMailTextPlaceholder.render/README.md) | `TrustedPlainMailTextPlaceholder.render` | `mail/domain/placeholders.py:165-166` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U352](units/U352_BaseRichMailTextPlaceholder.explanation/README.md) | `BaseRichMailTextPlaceholder.explanation` | `mail/domain/placeholders.py:196-197` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U353](units/U353_render_template_to_mail/README.md) | `render_template_to_mail` | `mail/domain/render.py:119-148` | 2 | 2 | 2/2 | 2 |
| [U354](units/U354_deliver_payload/README.md) | `deliver_payload` | `mail/domain/smtp.py:202-238` | 2 | 2 | 2/2 | 2 |
| [U355](units/U355_expire_stale_mails_periodic/README.md) | `expire_stale_mails_periodic` | `mail/receivers.py:15-20` | 2 | 2 | 2/2 | 2 |
| [U356](units/U356_task_send_outbox_mails/README.md) | `task_send_outbox_mails` | `mail/tasks.py:181-199` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U357](units/U357_ReviewAssignImportForm.clean_import_file/README.md) | `ReviewAssignImportForm.clean_import_file` | `orga/forms/review.py:243-249` | 2 | 1 | N/A (điều kiện 1/2) | 1 |
| [U358](units/U358_RemoveSpeakerForm.__init__/README.md) | `RemoveSpeakerForm.__init__` | `orga/forms/submission.py:45-48` | 2 | 2 | 2/2 | 1 |
| [U359](units/U359_AddSpeakerForm._render_invite/README.md) | `AddSpeakerForm._render_invite` | `orga/forms/submission.py:135-154` | 2 | 2 | 2/2 | 2 |
| [U360](units/U360_add_html_below_session_pages/README.md) | `add_html_below_session_pages` | `orga/receivers.py:37-45` | 2 | 2 | 2/2 | 2 |
| [U361](units/U361_SubmitterAccessCodeTable.render_maximum_uses/README.md) | `SubmitterAccessCodeTable.render_maximum_uses` | `orga/tables/cfp.py:77-78` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U362](units/U362_SubmitterAccessCodeTable.value_submission_types/README.md) | `SubmitterAccessCodeTable.value_submission_types` | `orga/tables/cfp.py:83-86` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U363](units/U363_TrackTable.__init__/README.md) | `TrackTable.__init__` | `orga/tables/cfp.py:181-185` | 2 | 2 | 2/2 | 2 |
| [U364](units/U364_SpeakerInformationTable.__init__/README.md) | `SpeakerInformationTable.__init__` | `orga/tables/speaker.py:63-67` | 2 | 2 | 2/2 | 2 |
| [U365](units/U365_SpeakerTable.value_has_arrived/README.md) | `SpeakerTable.value_has_arrived` | `orga/tables/speaker.py:285-288` | 2 | 2 | 2/2 | 2 |
| [U366](units/U366_SpeakerTable.render_speaker_type/README.md) | `SpeakerTable.render_speaker_type` | `orga/tables/speaker.py:318-321` | 2 | 2 | 2/2 | 2 |
| [U367](units/U367_ReviewTable._raw_score/README.md) | `ReviewTable._raw_score` | `orga/tables/submission.py:506-507` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U368](units/U368_RecoverView.dispatch/README.md) | `RecoverView.dispatch` | `orga/views/auth.py:126-131` | 2 | 1 | N/A (điều kiện 1/2) | 1 |
| [U369](units/U369_CfPTextDetail.form_valid/README.md) | `CfPTextDetail.form_valid` | `orga/views/cfp.py:158-179` | 2 | 1 | N/A (điều kiện 1/2) | 1 |
| [U370](units/U370_QuestionView.target_tables/README.md) | `QuestionView.target_tables` | `orga/views/cfp.py:250-251` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U371](units/U371_AccessCodeView.get_context_data/README.md) | `AccessCodeView.get_context_data` | `orga/views/cfp.py:766-774` | 2 | 2 | 2/2 | 2 |
| [U372](units/U372_EventReviewSettings.scores_formset/README.md) | `EventReviewSettings.scores_formset` | `orga/views/event.py:423-439` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U373](units/U373_TableExportView.get_queryset/README.md) | `TableExportView.get_queryset` | `orga/views/exports.py:58-64` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U374](units/U374_TableExportView.table_picker_form/README.md) | `TableExportView.table_picker_form` | `orga/views/exports.py:91-94` | 2 | 2 | 2/2 | 2 |
| [U375](units/U375_ExportDownloadMixin.get_async_download_filename/README.md) | `ExportDownloadMixin.get_async_download_filename` | `orga/views/exports.py:205-210` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U376](units/U376_ReviewDashboard.can_accept_submissions/README.md) | `ReviewDashboard.can_accept_submissions` | `orga/views/review.py:102-107` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U377](units/U377_BulkReview._build_row/README.md) | `BulkReview._build_row` | `orga/views/review.py:300-308` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U378](units/U378_SpeakerDetail.mails/README.md) | `SpeakerDetail.mails` | `orga/views/speaker.py:162-170` | 2 | 2 | 2/2 | 2 |
| [U379](units/U379_SpeakerInvite.get_object/README.md) | `SpeakerInvite.get_object` | `orga/views/speaker.py:276-280` | 2 | 2 | 2/2 | 2 |
| [U380](units/U380_SubmissionDelete.action_object_name/README.md) | `SubmissionDelete.action_object_name` | `orga/views/submission.py:331-334` | 2 | 2 | 2/2 | 1 |
| [U381](units/U381_UserForm.__init__/README.md) | `UserForm.__init__` | `person/interfaces/forms/auth.py:281-303` | 2 | 2 | 2/2 | 2 |
| [U382](units/U382_SpeakerProfileForm.clean_locale/README.md) | `SpeakerProfileForm.clean_locale` | `person/interfaces/forms/profile.py:155-156` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U383](units/U383_ProfilePictureMixin.avatar_url/README.md) | `ProfilePictureMixin.avatar_url` | `person/models/picture.py:42-50` | 2 | 2 | 2/2 | 2 |
| [U384](units/U384_validate_username/README.md) | `validate_username` | `person/models/user.py:63-69` | 2 | 2 | 2/2 | 2 |
| [U385](units/U385_User.get_initials/README.md) | `User.get_initials` | `person/models/user.py:204-205` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U386](units/U386_active_schedule_pks/README.md) | `active_schedule_pks` | `schedule/domain/room.py:35-39` | 2 | 2 | 2/2 | 2 |
| [U387](units/U387_Schedule.previous_schedule/README.md) | `Schedule.previous_schedule` | `schedule/models/schedule.py:114-118` | 2 | 2 | 2/2 | 2 |
| [U388](units/U388_TalkSlot.event/README.md) | `TalkSlot.event` | `schedule/models/slot.py:157-158` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U389](units/U389_TalkSlot.frab_slug/README.md) | `TalkSlot.frab_slug` | `schedule/models/slot.py:233-241` | 2 | 2 | 2/2 | 1 |
| [U390](units/U390_talks_for_event/README.md) | `talks_for_event` | `submission/domain/queries/submission.py:178-185` | 2 | 2 | 2/2 | 2 |
| [U391](units/U391_recalculate_event_scores/README.md) | `recalculate_event_scores` | `submission/domain/review.py:47-51` | 2 | 2 | 2/2 | 1 |
| [U392](units/U392_propagate_default_duration/README.md) | `propagate_default_duration` | `submission/domain/submission_type.py:9-13` | 2 | 2 | 2/2 | 1 |
| [U393](units/U393_question_scope_filters/README.md) | `question_scope_filters` | `submission/interfaces/filters.py:261-287` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U394](units/U394_ResourcesFilter.filter/README.md) | `ResourcesFilter.filter` | `submission/interfaces/filters.py:392-396` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U395](units/U395__locale_choices/README.md) | `_locale_choices` | `submission/interfaces/filters.py:406-411` | 2 | 1 | N/A (điều kiện 2/2) | 1 |
| [U396](units/U396_CfP.tag_limits/README.md) | `CfP.tag_limits` | `submission/models/cfp.py:208-210` | 2 | 1 | N/A (điều kiện 2/2) | 2 |
| [U397](units/U397_SubmissionType.default_duration_display/README.md) | `SubmissionType.default_duration_display` | `submission/models/type.py:87-91` | 2 | 2 | 2/2 | 2 |
| [U398](units/U398_reviewer_can_create_tags/README.md) | `reviewer_can_create_tags` | `submission/rules.py:14-21` | 2 | 3 | 4/4 | 3 |
| [U399](units/U399_can_be_removed/README.md) | `can_be_removed` | `submission/rules.py:85-90` | 2 | 3 | 4/4 | 3 |
| [U400](units/U400_can_view_reviewer_names/README.md) | `can_view_reviewer_names` | `submission/rules.py:122-129` | 2 | 3 | 4/4 | 3 |
