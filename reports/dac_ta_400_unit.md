# Đặc tả 400 unit — pretalx

Tài liệu đặc tả hộp đen cho 400 unit trong `reports/unit_branch_sample_400.csv` (repo `mchienn/pretalx`). Mã unit `U001`–`U400` là số thứ tự của dòng trong CSV, trùng với tiền tố mã test case hộp đen (ví dụ `U038-BB-07` là test case của unit `U038`).

## Quy ước

Mỗi unit có hai phần **bắt buộc** và một phần **tùy chọn**.

**1. Input**: tất cả dữ liệu mà unit đọc vào, kể cả dữ liệu không nằm trong tham số.

| Cột | Ý nghĩa |
|---|---|
| Tên | Tên tham số hoặc tên dữ liệu đọc vào |
| Nguồn | Chủ yếu: `tham số`; `self` (thuộc tính của đối tượng); `request` (dữ liệu của HTTP request); `DB` (dữ liệu trong cơ sở dữ liệu); `cấu hình` (thiết lập hoặc cờ tính năng của sự kiện); `môi trường` (thời gian hiện tại, ngôn ngữ đang dùng, settings). Các nguồn khác (`form`, `JSON`, phiên, cache, tín hiệu plugin…) được ghi trực tiếp |
| Kiểu | Kiểu Python hoặc kiểu đối tượng |
| Miền giá trị | Các giá trị mà unit phân biệt. Đây là cơ sở để chia lớp tương đương và chọn biên cho kiểm thử hộp đen |

**2. Output**: mỗi dòng nêu một điều kiện của Input và kết quả tương ứng. Kết quả có thể là giá trị trả về, ngoại lệ, hoặc thay đổi trạng thái (ghi DB, gửi mail, sửa đối tượng). Các dòng được viết sao cho mọi tổ hợp đầu vào đều rơi vào đúng một dòng. Nếu nhiều dòng cùng thỏa, dòng **đứng trước được ưu tiên**.

**3. Tùy chọn**: mục đích, tiền điều kiện, tác dụng phụ, ghi chú. Phần ghi chú có thể nêu điểm bất thường phát hiện được khi đọc mã.

Đặc tả mô tả unit **làm gì** (quan hệ giữa vào và ra). Nó không mô tả unit **làm như thế nào**, nên không ghi số dòng hay tên biến cục bộ trong Input và Output. Vị trí mã nguồn chỉ ghi ở dòng tiêu đề để tra cứu.

Ký hiệu:
- "rỗng" nghĩa là giá trị falsy (`None`, `""`, `[]`, `0`) khi unit xử lý chúng như nhau.
- "—" nghĩa là không áp dụng.
- Chuỗi thông báo được rút gọn bằng "…" khi nội dung đầy đủ không cần thiết để phân biệt kết quả.

## Chỉ mục

| Mã | Unit | Tệp | CC |
|---|---|---|---|
| [U001](#u001) | `SpeakerProfileForm.__init__` | `person/interfaces/forms/profile.py` | 38 |
| [U002](#u002) | `copy_event_data` | `event/domain/event.py` | 33 |
| [U003](#u003) | `SubmissionOrgaForm.__init__` | `submission/interfaces/forms/submission.py` | 30 |
| [U004](#u004) | `build_widget_data` | `schedule/interfaces/widget.py` | 29 |
| [U005](#u005) | `_deserialize_changes` | `schedule/domain/changes.py` | 28 |
| [U006](#u006) | `ReviewTable.__init__` | `orga/tables/submission.py` | 27 |
| [U007](#u007) | `form_media` | `common/templatetags/form_media.py` | 26 |
| [U008](#u008) | `SubmissionContent.form_valid` | `orga/views/submission.py` | 26 |
| [U009](#u009) | `SubmitWizard.dispatch` | `cfp/views/wizard.py` | 25 |
| [U010](#u010) | `change_row` | `common/templatetags/history.py` | 25 |
| [U011](#u011) | `TableExportForm.__init__` | `common/forms/exports.py` | 24 |
| [U012](#u012) | `bulk_create_drafts` | `mail/domain/queue.py` | 24 |
| [U013](#u013) | `WriteSessionMailForm.clean` | `mail/interfaces/forms/compose.py` | 24 |
| [U014](#u014) | `ScheduleData.data` | `schedule/interfaces/exporters.py` | 23 |
| [U015](#u015) | `nav_typeahead` | `orga/views/typeahead.py` | 22 |
| [U016](#u016) | `TablePreferencesForm.__init__` | `common/forms/tables.py` | 21 |
| [U017](#u017) | `render_diff` | `common/text/diff.py` | 20 |
| [U018](#u018) | `get_mail_context` | `mail/domain/context.py` | 20 |
| [U019](#u019) | `merge_speaker_profiles` | `person/domain/profile.py` | 20 |
| [U020](#u020) | `draw_grid_for_day` | `agenda/views/ascii.py` | 19 |
| [U021](#u021) | `ApiPermission._has_permission` | `api/permissions.py` | 19 |
| [U022](#u022) | `resolve_log_changes` | `common/log.py` | 19 |
| [U023](#u023) | `XLSXSerializer.render` | `common/tables/export.py` | 19 |
| [U024](#u024) | `check_access_permissions` | `event/validators/organiser.py` | 19 |
| [U025](#u025) | `missing_questions_for_speaker` | `submission/domain/queries/question.py` | 19 |
| [U026](#u026) | `InfoStep.done` | `cfp/flow/steps.py` | 18 |
| [U027](#u027) | `QuestionColumn.value` | `common/tables/columns.py` | 18 |
| [U028](#u028) | `get_talk_warnings` | `schedule/domain/warnings.py` | 18 |
| [U029](#u029) | `SubmissionsEditView.form_valid` | `cfp/views/user.py` | 17 |
| [U030](#u030) | `TableExportForm._get_columns` | `common/forms/exports.py` | 17 |
| [U031](#u031) | `EventMiddleware.__call__` | `common/middleware/event.py` | 17 |
| [U032](#u032) | `LogMixin.log_action` | `common/models/mixins.py` | 17 |
| [U033](#u033) | `PretalxTable._apply_ordering` | `common/tables/table.py` | 17 |
| [U034](#u034) | `etag_cache_page` | `common/views/cache.py` | 17 |
| [U035](#u035) | `orga_events` | `orga/context_processors.py` | 17 |
| [U036](#u036) | `ReviewTable._load_all_scores` | `orga/tables/submission.py` | 17 |
| [U037](#u037) | `SpeakerMergeForm.__init__` | `person/interfaces/forms/profile.py` | 17 |
| [U038](#u038) | `Submission.editable` | `submission/models/submission.py` | 17 |
| [U039](#u039) | `talk_card` | `agenda/views/ascii.py` | 16 |
| [U040](#u040) | `SubmitWizard.done` | `cfp/views/wizard.py` | 16 |
| [U041](#u041) | `ProfilePictureField.clean` | `common/forms/fields.py` | 16 |
| [U042](#u042) | `CfPEditorMixin._build_field_data` | `orga/views/cfp.py` | 16 |
| [U043](#u043) | `FrabJsonExporter._get_data` | `schedule/interfaces/exporters.py` | 16 |
| [U044](#u044) | `ProfilePictureWidget.get_context` | `common/forms/widgets.py` | 15 |
| [U045](#u045) | `activitylog_object_parts` | `common/log.py` | 15 |
| [U046](#u046) | `Command.handle` | `common/management/commands/shell.py` | 15 |
| [U047](#u047) | `ActionsColumn.render` | `common/tables/columns.py` | 15 |
| [U048](#u048) | `build_changelog` | `schedule/domain/changelog.py` | 15 |
| [U049](#u049) | `set_submission_state` | `submission/domain/submission.py` | 15 |
| [U050](#u050) | `TalkSlotViewSet.get_queryset` | `api/views/schedule.py` | 14 |
| [U051](#u051) | `get_font_css` | `common/fonts.py` | 14 |
| [U052](#u052) | `process_image` | `common/image.py` | 14 |
| [U053](#u053) | `EventDashboardView.get_attention_items` | `orga/views/dashboard.py` | 14 |
| [U054](#u054) | `UserSettings.post` | `orga/views/person.py` | 14 |
| [U055](#u055) | `ReviewDashboard.post` | `orga/views/review.py` | 14 |
| [U056](#u056) | `calculate_schedule_changes` | `schedule/domain/changes.py` | 14 |
| [U057](#u057) | `_handle_submission_move` | `schedule/domain/changes.py` | 14 |
| [U058](#u058) | `apply_uploaded_options` | `submission/domain/question.py` | 14 |
| [U059](#u059) | `draw_dt_line` | `agenda/views/ascii.py` | 13 |
| [U060](#u060) | `AnswerViewSet.perform_create` | `api/views/question.py` | 13 |
| [U061](#u061) | `RequestRequire.__init__` | `cfp/forms.py` | 13 |
| [U062](#u062) | `FormLoggingMixin.form_valid` | `common/views/generic.py` | 13 |
| [U063](#u063) | `AsyncFileDownloadMixin._check_task_status` | `common/views/mixins.py` | 13 |
| [U064](#u064) | `QuestionView.form_valid` | `orga/views/cfp.py` | 13 |
| [U065](#u065) | `EventDashboardView.get_context_data` | `orga/views/dashboard.py` | 13 |
| [U066](#u066) | `create_submission` | `submission/domain/submission.py` | 13 |
| [U067](#u067) | `SubmissionOrgaForm._configure_attendee_signup_required` | `submission/interfaces/forms/submission.py` | 13 |
| [U068](#u068) | `Answer.answer_string` | `submission/models/question.py` | 13 |
| [U069](#u069) | `ProfileView.post` | `cfp/views/user.py` | 12 |
| [U070](#u070) | `HierarkeyMixin.save` | `common/forms/mixins.py` | 12 |
| [U071](#u071) | `ProfilePictureWidget.picture_options` | `common/forms/widgets.py` | 12 |
| [U072](#u072) | `SessionMiddleware.process_response` | `common/middleware/domains.py` | 12 |
| [U073](#u073) | `LogMixin.get_instance_data` | `common/models/mixins.py` | 12 |
| [U074](#u074) | `XLSXSerializer.format_value` | `common/tables/export.py` | 12 |
| [U075](#u075) | `log_initial` | `common/text/console.py` | 12 |
| [U076](#u076) | `update_check` | `common/update_check.py` | 12 |
| [U077](#u077) | `save_draft` | `mail/domain/queue.py` | 12 |
| [U078](#u078) | `resolve_envelope` | `mail/domain/smtp.py` | 12 |
| [U079](#u079) | `MailSettingsForm.clean` | `mail/interfaces/forms/config.py` | 12 |
| [U080](#u080) | `User.get_permissions_for_event` | `person/models/user.py` | 12 |
| [U081](#u081) | `_serialize_changes` | `schedule/domain/changes.py` | 12 |
| [U082](#u082) | `_overlapping_pks` | `schedule/domain/warnings.py` | 12 |
| [U083](#u083) | `available_submission_types_for_submitter` | `submission/domain/submission.py` | 12 |
| [U084](#u084) | `ReviewScoreCategoryForm.clean` | `submission/interfaces/forms/review.py` | 12 |
| [U085](#u085) | `widget_data` | `agenda/views/widget.py` | 11 |
| [U086](#u086) | `ReviewViewSet.get_queryset` | `api/views/review.py` | 11 |
| [U087](#u087) | `check_system_email` | `common/checks.py` | 11 |
| [U088](#u088) | `Command.build_cfp_stage` | `common/management/commands/create_test_event.py` | 11 |
| [U089](#u089) | `EventMiddleware._handle_domain` | `common/middleware/event.py` | 11 |
| [U090](#u090) | `PretalxTable.order_by` | `common/tables/table.py` | 11 |
| [U091](#u091) | `PretalxTable._set_columns` | `common/tables/table.py` | 11 |
| [U092](#u092) | `PretalxTable._merge_ordering` | `common/tables/table.py` | 11 |
| [U093](#u093) | `PretalxTable.configure` | `common/tables/table.py` | 11 |
| [U094](#u094) | `shortlink_view` | `common/views/shortlink.py` | 11 |
| [U095](#u095) | `_scan_markdown_state` | `mail/domain/preview.py` | 11 |
| [U096](#u096) | `send_draft` | `mail/domain/send.py` | 11 |
| [U097](#u097) | `MailDetailForm.save` | `mail/interfaces/forms/queued_mail.py` | 11 |
| [U098](#u098) | `QuestionView.base_search_url` | `orga/views/cfp.py` | 11 |
| [U099](#u099) | `BulkTagging.post` | `orga/views/review.py` | 11 |
| [U100](#u100) | `get_all_talk_warnings` | `schedule/domain/warnings.py` | 11 |
| [U101](#u101) | `get_line_parts` | `agenda/views/ascii.py` | 10 |
| [U102](#u102) | `ScheduleView.get` | `agenda/views/schedule.py` | 10 |
| [U103](#u103) | `get_font_definitions` | `common/fonts.py` | 10 |
| [U104](#u104) | `Command.handle` | `common/management/commands/init.py` | 10 |
| [U105](#u105) | `EventPluginSignal._is_active` | `common/signals.py` | 10 |
| [U106](#u106) | `EventForm.__init__` | `event/interfaces/forms/event.py` | 10 |
| [U107](#u107) | `PreferencesView.post` | `orga/views/person.py` | 10 |
| [U108](#u108) | `questions_for_user` | `submission/domain/queries/question.py` | 10 |
| [U109](#u109) | `_resolve_fonts` | `submission/interfaces/cards.py` | 10 |
| [U110](#u110) | `QuestionOrgaForm.clean_options` | `submission/interfaces/forms/question.py` | 10 |
| [U111](#u111) | `SubmissionInfoForm._prefill_initial` | `submission/interfaces/forms/submission.py` | 10 |
| [U112](#u112) | `AnswerSerializer.validate` | `api/serializers/question.py` | 9 |
| [U113](#u113) | `SubmissionSerializer.get_resources` | `api/serializers/submission.py` | 9 |
| [U114](#u114) | `generic_event_prefetch` | `common/domain/queries/log.py` | 9 |
| [U115](#u115) | `EnhancedSelectMixin.create_option` | `common/forms/widgets.py` | 9 |
| [U116](#u116) | `settings_snapshot` | `common/log.py` | 9 |
| [U117](#u117) | `EventMiddleware._select_locale` | `common/middleware/event.py` | 9 |
| [U118](#u118) | `RejectInvalidInputMiddleware.process_request` | `common/middleware/security.py` | 9 |
| [U119](#u119) | `form_errors` | `common/templatetags/form_errors.py` | 9 |
| [U120](#u120) | `Event.clean` | `event/models/event.py` | 9 |
| [U121](#u121) | `filter_recipients` | `mail/domain/smtp.py` | 9 |
| [U122](#u122) | `serialize_slot` | `orga/views/schedule.py` | 9 |
| [U123](#u123) | `QuestionAnswerFilter.filter` | `submission/interfaces/filters.py` | 9 |
| [U124](#u124) | `QuestionOrgaForm._get_pending_option_count` | `submission/interfaces/forms/question.py` | 9 |
| [U125](#u125) | `ReviewScoreCategoryForm.save` | `submission/interfaces/forms/review.py` | 9 |
| [U126](#u126) | `SpeakerSerializer.get_answers` | `api/serializers/speaker.py` | 8 |
| [U127](#u127) | `SubmissionViewSet.get_queryset` | `api/views/submission.py` | 8 |
| [U128](#u128) | `CfPFlow.__init__` | `cfp/flow/flow.py` | 8 |
| [U129](#u129) | `CfPFlow.update_field_config` | `cfp/flow/flow.py` | 8 |
| [U130](#u130) | `LocaleSet.get` | `cfp/views/locale.py` | 8 |
| [U131](#u131) | `parse_attributes` | `common/components.py` | 8 |
| [U132](#u132) | `get_language_from_query` | `common/middleware/locale.py` | 8 |
| [U133](#u133) | `_remap_filter` | `common/receivers.py` | 8 |
| [U134](#u134) | `EventPluginSignal.send` | `common/signals.py` | 8 |
| [U135](#u135) | `CSVSerializer.format_value` | `common/tables/export.py` | 8 |
| [U136](#u136) | `QuestionColumnMixin._load_all_answers` | `common/tables/table.py` | 8 |
| [U137](#u137) | `PretalxTable.has_event_permission` | `common/tables/table.py` | 8 |
| [U138](#u138) | `PretalxTable.as_values` | `common/tables/table.py` | 8 |
| [U139](#u139) | `CRUDView.get_url_pattern` | `common/views/generic.py` | 8 |
| [U140](#u140) | `post_create_event` | `event/domain/event.py` | 8 |
| [U141](#u141) | `EventWizardPluginForm.__init__` | `event/interfaces/forms/event.py` | 8 |
| [U142](#u142) | `get_used_placeholders` | `mail/domain/placeholders.py` | 8 |
| [U143](#u143) | `CfPEditorMixin._get_ordered_field_keys` | `orga/views/cfp.py` | 8 |
| [U144](#u144) | `TalkUpdate.patch` | `orga/views/schedule.py` | 8 |
| [U145](#u145) | `_signup_capacity_warnings` | `schedule/domain/warnings.py` | 8 |
| [U146](#u146) | `reorder_speakers` | `submission/domain/submission.py` | 8 |
| [U147](#u147) | `get_option_count_help_text` | `submission/validators/question.py` | 8 |
| [U148](#u148) | `SpeakerView.get_context_data` | `agenda/views/speaker.py` | 7 |
| [U149](#u149) | `CfPFormMixin._update_cfp_texts` | `cfp/forms.py` | 7 |
| [U150](#u150) | `PretalxCeleryExceptionReporter.get_extra_intro` | `common/exceptions.py` | 7 |
| [U151](#u151) | `JsonSubfieldMixin.__init__` | `common/forms/mixins.py` | 7 |
| [U152](#u152) | `FunctionOrderMixin.__init__` | `common/tables/columns.py` | 7 |
| [U153](#u153) | `TemplateColumn.render` | `common/tables/columns.py` | 7 |
| [U154](#u154) | `ActionsColumn._render_button` | `common/tables/columns.py` | 7 |
| [U155](#u155) | `ChoiceFilter._grouped_choices` | `common/tables/filters.py` | 7 |
| [U156](#u156) | `TableFilterSet.values` | `common/tables/filters.py` | 7 |
| [U157](#u157) | `task_cleanup_file` | `common/tasks.py` | 7 |
| [U158](#u158) | `datetimerange` | `common/templatetags/datetimerange.py` | 7 |
| [U159](#u159) | `daterange_es` | `common/text/daterange.py` | 7 |
| [U160](#u160) | `Button.__init__` | `common/ui.py` | 7 |
| [U161](#u161) | `OrgaTableMixin.get_paginate_by` | `common/views/generic.py` | 7 |
| [U162](#u162) | `OrgaTableMixin.get_table_pagination` | `common/views/generic.py` | 7 |
| [U163](#u163) | `AsyncFileDownloadMixin.handle_async_download` | `common/views/mixins.py` | 7 |
| [U164](#u164) | `AsyncTaskProgressMixin._check_task_progress` | `common/views/mixins.py` | 7 |
| [U165](#u165) | `custom_domain_points_to_site` | `event/validators/event.py` | 7 |
| [U166](#u166) | `ReviewAssignmentForm.__init__` | `orga/forms/review.py` | 7 |
| [U167](#u167) | `AddSpeakerForm.__init__` | `orga/forms/submission.py` | 7 |
| [U168](#u168) | `AddSpeakerForm._resolve_speaker` | `orga/forms/submission.py` | 7 |
| [U169](#u169) | `QuestionView.get_context_data` | `orga/views/cfp.py` | 7 |
| [U170](#u170) | `EventLive.post` | `orga/views/event.py` | 7 |
| [U171](#u171) | `BulkReview.post` | `orga/views/review.py` | 7 |
| [U172](#u172) | `TalkList.post` | `orga/views/schedule.py` | 7 |
| [U173](#u173) | `UserEventPreferences._retrieve_parent` | `person/models/preferences.py` | 7 |
| [U174](#u174) | `merged_speaker_availabilities` | `schedule/domain/availability.py` | 7 |
| [U175](#u175) | `build_slot_vevent` | `schedule/domain/ical.py` | 7 |
| [U176](#u176) | `TalkSlot.clean` | `schedule/models/slot.py` | 7 |
| [U177](#u177) | `validate_slot_within_event` | `schedule/validators/slot.py` | 7 |
| [U178](#u178) | `InfoForm.clean_additional_speaker` | `submission/interfaces/forms/submission.py` | 7 |
| [U179](#u179) | `SpeakerOrgaSerializer.__init__` | `api/serializers/speaker.py` | 6 |
| [U180](#u180) | `SubmissionSerializer.get_tags` | `api/serializers/submission.py` | 6 |
| [U181](#u181) | `FeedbackViewSet.get_queryset` | `api/views/feedback.py` | 6 |
| [U182](#u182) | `RequestRequire.get_help_text` | `cfp/forms.py` | 6 |
| [U183](#u183) | `RequestRequire.validate_tag_count` | `cfp/forms.py` | 6 |
| [U184](#u184) | `TableExportForm._get_ordering` | `common/forms/exports.py` | 6 |
| [U185](#u185) | `LogMixin.delete` | `common/models/mixins.py` | 6 |
| [U186](#u186) | `PretalxTable._validate_ordering` | `common/tables/table.py` | 6 |
| [U187](#u187) | `validate_key` | `common/text/css.py` | 6 |
| [U188](#u188) | `validate_attendee_signup_settings` | `event/validators/event.py` | 6 |
| [U189](#u189) | `assert_rendered` | `mail/domain/render.py` | 6 |
| [U190](#u190) | `HtmlExportDownloadView.get` | `orga/views/exports.py` | 6 |
| [U191](#u191) | `create_speaker_profile` | `person/domain/profile.py` | 6 |
| [U192](#u192) | `shred_user` | `person/domain/user.py` | 6 |
| [U193](#u193) | `get_client_ip` | `person/interfaces/forms/auth.py` | 6 |
| [U194](#u194) | `update_review_phase` | `submission/domain/review.py` | 6 |
| [U195](#u195) | `QuestionsForm.save` | `submission/interfaces/forms/question.py` | 6 |
| [U196](#u196) | `SubmissionInfoForm._configure_submission_types` | `submission/interfaces/forms/submission.py` | 6 |
| [U197](#u197) | `SubmissionOrgaForm.clean` | `submission/interfaces/forms/submission.py` | 6 |
| [U198](#u198) | `Submission.active_resources` | `submission/models/submission.py` | 6 |
| [U199](#u199) | `Submission.requires_signup` | `submission/models/submission.py` | 6 |
| [U200](#u200) | `validate_option_count` | `submission/validators/question.py` | 6 |
| [U201](#u201) | `event_talk_urls` | `agenda/html_export.py` | 5 |
| [U202](#u202) | `ProfileStep.set_data` | `cfp/flow/steps.py` | 5 |
| [U203](#u203) | `RequestRequire.validate_field_length` | `cfp/forms.py` | 5 |
| [U204](#u204) | `I18nLabelMixin.id_for_label` | `common/forms/widgets.py` | 5 |
| [U205](#u205) | `TableExport.config` | `common/models/exports.py` | 5 |
| [U206](#u206) | `StaleTolerantGenericForeignKeyDescriptor.__get__` | `common/models/fields.py` | 5 |
| [U207](#u207) | `filters_to_querydict` | `common/tables/export.py` | 5 |
| [U208](#u208) | `PretalxTable._reflect_data_ordering` | `common/tables/table.py` | 5 |
| [U209](#u209) | `PretalxTable._is_model_field` | `common/tables/table.py` | 5 |
| [U210](#u210) | `task_process_image` | `common/tasks.py` | 5 |
| [U211](#u211) | `apply_date_edit` | `event/domain/event.py` | 5 |
| [U212](#u212) | `user_teams_in_organiser` | `event/domain/queries/team.py` | 5 |
| [U213](#u213) | `can_view_speaker_names` | `orga/rules.py` | 5 |
| [U214](#u214) | `QuestionView.order_handler` | `orga/views/cfp.py` | 5 |
| [U215](#u215) | `ReviewSubmission.form_valid` | `orga/views/review.py` | 5 |
| [U216](#u216) | `ReviewSubmission.post` | `orga/views/review.py` | 5 |
| [U217](#u217) | `ScheduleAvailabilities.get` | `orga/views/schedule.py` | 5 |
| [U218](#u218) | `SubmissionContent._formset` | `orga/views/submission.py` | 5 |
| [U219](#u219) | `SpeakerLoginInfoForm.clean` | `person/interfaces/forms/auth.py` | 5 |
| [U220](#u220) | `search_submissions` | `submission/domain/queries/submission.py` | 5 |
| [U221](#u221) | `ReviewForm.clean` | `submission/interfaces/forms/review.py` | 5 |
| [U222](#u222) | `validate_resource_link_xor_file` | `submission/validators/resource.py` | 5 |
| [U223](#u223) | `validate_unique_track_name` | `submission/validators/track.py` | 5 |
| [U224](#u224) | `is_agenda_visible` | `agenda/rules.py` | 4 |
| [U225](#u225) | `ScheduleMixin.get_object` | `agenda/views/schedule.py` | 4 |
| [U226](#u226) | `TiebreakerOrderingFilter.get_ordering` | `api/filters/ordering.py` | 4 |
| [U227](#u227) | `InfoStep.get_form_initial` | `cfp/flow/steps.py` | 4 |
| [U228](#u228) | `AvailabilitiesField._parse_availabilities_json` | `common/forms/fields.py` | 4 |
| [U229](#u229) | `JsonSubfieldMixin._apply_json_subfields` | `common/forms/mixins.py` | 4 |
| [U230](#u230) | `TablePreferencesForm._is_configurable` | `common/forms/tables.py` | 4 |
| [U231](#u231) | `settings_keys` | `common/log.py` | 4 |
| [U232](#u232) | `drop_sensitive_keys` | `common/models/mixins.py` | 4 |
| [U233](#u233) | `PretalxTable.export_columns` | `common/tables/table.py` | 4 |
| [U234](#u234) | `PretalxTable.current_ordering` | `common/tables/table.py` | 4 |
| [U235](#u235) | `task_generate_thumbnails` | `common/tasks.py` | 4 |
| [U236](#u236) | `times` | `common/templatetags/times.py` | 4 |
| [U237](#u237) | `detect_markdown` | `common/text/diff.py` | 4 |
| [U238](#u238) | `CRUDView.get_success_url` | `common/views/generic.py` | 4 |
| [U239](#u239) | `GenericVerifyView.render_result` | `common/views/verification.py` | 4 |
| [U240](#u240) | `build_session_mail_task_data` | `mail/domain/compose.py` | 4 |
| [U241](#u241) | `MailContext.render_placeholder` | `mail/domain/context.py` | 4 |
| [U242](#u242) | `_validate_safe_extra_context` | `mail/domain/context.py` | 4 |
| [U243](#u243) | `mail_backend_for_event` | `mail/domain/smtp.py` | 4 |
| [U244](#u244) | `MailTemplateForm.__init__` | `mail/interfaces/forms/template.py` | 4 |
| [U245](#u245) | `task_create_mails_for_template` | `mail/tasks.py` | 4 |
| [U246](#u246) | `SubmissionValuesMixin.get_filter_options` | `orga/tables/submission.py` | 4 |
| [U247](#u247) | `ReviewTable.get_can_see_all_reviews` | `orga/tables/submission.py` | 4 |
| [U248](#u248) | `get_field_label` | `orga/views/cfp.py` | 4 |
| [U249](#u249) | `MailDetail.form_valid` | `orga/views/mails.py` | 4 |
| [U250](#u250) | `Anonymise.form_valid` | `orga/views/submission.py` | 4 |
| [U251](#u251) | `is_only_reviewer` | `person/rules.py` | 4 |
| [U252](#u252) | `is_deletable_speaker_profile` | `person/rules.py` | 4 |
| [U253](#u253) | `Availability.union` | `schedule/models/availability.py` | 4 |
| [U254](#u254) | `set_pending_state` | `submission/domain/submission.py` | 4 |
| [U255](#u255) | `SubmissionCard.draw` | `submission/interfaces/cards.py` | 4 |
| [U256](#u256) | `_build_datetime` | `submission/interfaces/forms/question.py` | 4 |
| [U257](#u257) | `version_prefix` | `agenda/views/widget.py` | 3 |
| [U258](#u258) | `AnswerCreateSerializer.__init__` | `api/serializers/question.py` | 3 |
| [U259](#u259) | `TalkSlotOrgaSerializer.validate_description` | `api/serializers/schedule.py` | 3 |
| [U260](#u260) | `QuestionViewSet.icon` | `api/views/question.py` | 3 |
| [U261](#u261) | `RoomViewSet.get_unversioned_serializer_class` | `api/views/room.py` | 3 |
| [U262](#u262) | `TemplateFlowStep.get_context_data` | `cfp/flow/base.py` | 3 |
| [U263](#u263) | `ProfileView.profile_form` | `cfp/views/user.py` | 3 |
| [U264](#u264) | `SubmissionConfirmView.dispatch` | `cfp/views/user.py` | 3 |
| [U265](#u265) | `SubmissionsEditView.signup_enabled` | `cfp/views/user.py` | 3 |
| [U266](#u266) | `check_admin_email` | `common/checks.py` | 3 |
| [U267](#u267) | `check_pillow_webp` | `common/checks.py` | 3 |
| [U268](#u268) | `PretalxAdminEmailHandler.emit` | `common/exceptions.py` | 3 |
| [U269](#u269) | `CssField.has_changed` | `common/forms/fields.py` | 3 |
| [U270](#u270) | `DateTimeField.to_python` | `common/forms/fields.py` | 3 |
| [U271](#u271) | `add_attribute` | `common/forms/widgets.py` | 3 |
| [U272](#u272) | `Command.build_room` | `common/management/commands/create_test_event.py` | 3 |
| [U273](#u273) | `_score_prefix` | `common/receivers.py` | 3 |
| [U274](#u274) | `generate_script_tag` | `common/templatetags/vite.py` | 3 |
| [U275](#u275) | `get_database_info` | `common/update_check.py` | 3 |
| [U276](#u276) | `error_view` | `common/views/errors.py` | 3 |
| [U277](#u277) | `OrgaTableMixin.get_queryset` | `common/views/generic.py` | 3 |
| [U278](#u278) | `ActionConfirmMixin.action_back_url` | `common/views/mixins.py` | 3 |
| [U279](#u279) | `ActionConfirmMixin.get_context_data` | `common/views/mixins.py` | 3 |
| [U280](#u280) | `LargeResultSetPaginator.page` | `common/views/pagination.py` | 3 |
| [U281](#u281) | `_is_samesite_referer` | `common/views/redirect.py` | 3 |
| [U282](#u282) | `EventWizardOrganiserForm.submitted_organiser` | `event/interfaces/forms/event.py` | 3 |
| [U283](#u283) | `can_change_any_organiser_settings` | `event/rules.py` | 3 |
| [U284](#u284) | `render_to_mail` | `mail/domain/render.py` | 3 |
| [U285](#u285) | `MailSettingsForm.__init__` | `mail/interfaces/forms/config.py` | 3 |
| [U286](#u286) | `SubmissionValuesMixin._anonymisable` | `orga/tables/submission.py` | 3 |
| [U287](#u287) | `TestMailView.post` | `orga/views/admin.py` | 3 |
| [U288](#u288) | `VerifyView.get_success_url` | `orga/views/auth.py` | 3 |
| [U289](#u289) | `QuestionView.get_generic_title` | `orga/views/cfp.py` | 3 |
| [U290](#u290) | `TeamMemberDelete.post` | `orga/views/organiser.py` | 3 |
| [U291](#u291) | `OrganiserDetail.get_context_data` | `orga/views/organiser.py` | 3 |
| [U292](#u292) | `ReviewSubmission.qform` | `orga/views/review.py` | 3 |
| [U293](#u293) | `ReviewAssignment.form_type` | `orga/views/review.py` | 3 |
| [U294](#u294) | `RoomHide.perform_action` | `orga/views/schedule.py` | 3 |
| [U295](#u295) | `SpeakerCreate.form_valid` | `orga/views/speaker.py` | 3 |
| [U296](#u296) | `SubmissionDelete.action_text` | `orga/views/submission.py` | 3 |
| [U297](#u297) | `SubmissionSpeakersReorder.post` | `orga/views/submission.py` | 3 |
| [U298](#u298) | `set_verification_state` | `person/domain/verification.py` | 3 |
| [U299](#u299) | `UserForm._increment_rate_limit` | `person/interfaces/forms/auth.py` | 3 |
| [U300](#u300) | `UserForm._clean_register` | `person/interfaces/forms/auth.py` | 3 |
| [U301](#u301) | `SpeakerAvailabilityForm.save` | `person/interfaces/forms/profile.py` | 3 |
| [U302](#u302) | `get_full_notifications` | `schedule/domain/notifications.py` | 3 |
| [U303](#u303) | `TalkSlot.signup_status` | `schedule/models/slot.py` | 3 |
| [U304](#u304) | `redeem_access_code` | `submission/domain/access_code.py` | 3 |
| [U305](#u305) | `submission_state_facets` | `submission/domain/queries/submission.py` | 3 |
| [U306](#u306) | `SubmitterAccessCodeForm.__init__` | `submission/interfaces/forms/access_code.py` | 3 |
| [U307](#u307) | `_build_boolean` | `submission/interfaces/forms/question.py` | 3 |
| [U308](#u308) | `ReviewScoreCategory.clean` | `submission/models/review.py` | 3 |
| [U309](#u309) | `Submission.integer_uuid` | `submission/models/submission.py` | 3 |
| [U310](#u310) | `validate_speakers_within_limit` | `submission/validators/speaker.py` | 3 |
| [U311](#u311) | `event_uses_feedback` | `agenda/rules.py` | 2 |
| [U312](#u312) | `draw_ascii_schedule` | `agenda/views/ascii.py` | 2 |
| [U313](#u313) | `SignupMixin.dispatch` | `agenda/views/talk.py` | 2 |
| [U314](#u314) | `FeedbackWriteSerializer.__init__` | `api/serializers/feedback.py` | 2 |
| [U315](#u315) | `MailTemplateSerializer.validate_subject` | `api/serializers/mail.py` | 2 |
| [U316](#u316) | `AnswerOptionViewSet.get_queryset` | `api/views/question.py` | 2 |
| [U317](#u317) | `AnswerOptionViewSet.get_unversioned_serializer_class` | `api/views/question.py` | 2 |
| [U318](#u318) | `ScheduleViewSet.release` | `api/views/schedule.py` | 2 |
| [U319](#u319) | `SpeakerViewSet.can_change_submissions` | `api/views/speaker.py` | 2 |
| [U320](#u320) | `SpeakerViewSet.get_serializer_context` | `api/views/speaker.py` | 2 |
| [U321](#u321) | `TeamViewSet.invite` | `api/views/team.py` | 2 |
| [U322](#u322) | `EventStartpage.access_code` | `cfp/views/event.py` | 2 |
| [U323](#u323) | `DeleteAccountView.post` | `cfp/views/user.py` | 2 |
| [U324](#u324) | `ImageField.validate` | `common/forms/fields.py` | 2 |
| [U325](#u325) | `CssField.clean` | `common/forms/fields.py` | 2 |
| [U326](#u326) | `_save_image_as_webp` | `common/image.py` | 2 |
| [U327](#u327) | `get_thumbnail_field_name` | `common/image.py` | 2 |
| [U328](#u328) | `SessionValidityMiddleware.__call__` | `common/middleware/security.py` | 2 |
| [U329](#u329) | `SessionValidityMiddleware.login_url` | `common/middleware/security.py` | 2 |
| [U330](#u330) | `CachedFile.session_key_for_request` | `common/models/file.py` | 2 |
| [U331](#u331) | `ActivityLog.json_data` | `common/models/log.py` | 2 |
| [U332](#u332) | `ColourColumn.value` | `common/tables/columns.py` | 2 |
| [U333](#u333) | `QuestionColumn.apply_custom_ordering` | `common/tables/columns.py` | 2 |
| [U334](#u334) | `TableSerializer.__init__` | `common/tables/export.py` | 2 |
| [U335](#u335) | `render_export` | `common/tables/export.py` | 2 |
| [U336](#u336) | `TableFilter.field` | `common/tables/filters.py` | 2 |
| [U337](#u337) | `TableFilter.template_name` | `common/tables/filters.py` | 2 |
| [U338](#u338) | `BooleanFilter.get_pills` | `common/tables/filters.py` | 2 |
| [U339](#u339) | `TableFilterSet.filtered_count` | `common/tables/filters.py` | 2 |
| [U340](#u340) | `title_segment` | `common/templatetags/page_title.py` | 2 |
| [U341](#u341) | `render_markdown_plaintext` | `common/templatetags/rich_text.py` | 2 |
| [U342](#u342) | `_channel_luminance` | `common/ui.py` | 2 |
| [U343](#u343) | `CreateOrUpdateView.get_log_action` | `common/views/generic.py` | 2 |
| [U344](#u344) | `CRUDView.permission_object` | `common/views/generic.py` | 2 |
| [U345](#u345) | `CRUDView.get_back_button` | `common/views/generic.py` | 2 |
| [U346](#u346) | `OrgaTableMixin._clamp_page_size` | `common/views/generic.py` | 2 |
| [U347](#u347) | `OrgaTableMixin.get_table_kwargs` | `common/views/generic.py` | 2 |
| [U348](#u348) | `Filterable.filterset` | `common/views/mixins.py` | 2 |
| [U349](#u349) | `EventForm._init_attendee_signup_fields` | `event/interfaces/forms/event.py` | 2 |
| [U350](#u350) | `BaseEventExtraLinkFormSet.save_new` | `event/interfaces/forms/event.py` | 2 |
| [U351](#u351) | `TrustedPlainMailTextPlaceholder.render` | `mail/domain/placeholders.py` | 2 |
| [U352](#u352) | `BaseRichMailTextPlaceholder.explanation` | `mail/domain/placeholders.py` | 2 |
| [U353](#u353) | `render_template_to_mail` | `mail/domain/render.py` | 2 |
| [U354](#u354) | `deliver_payload` | `mail/domain/smtp.py` | 2 |
| [U355](#u355) | `expire_stale_mails_periodic` | `mail/receivers.py` | 2 |
| [U356](#u356) | `task_send_outbox_mails` | `mail/tasks.py` | 2 |
| [U357](#u357) | `ReviewAssignImportForm.clean_import_file` | `orga/forms/review.py` | 2 |
| [U358](#u358) | `RemoveSpeakerForm.__init__` | `orga/forms/submission.py` | 2 |
| [U359](#u359) | `AddSpeakerForm._render_invite` | `orga/forms/submission.py` | 2 |
| [U360](#u360) | `add_html_below_session_pages` | `orga/receivers.py` | 2 |
| [U361](#u361) | `SubmitterAccessCodeTable.render_maximum_uses` | `orga/tables/cfp.py` | 2 |
| [U362](#u362) | `SubmitterAccessCodeTable.value_submission_types` | `orga/tables/cfp.py` | 2 |
| [U363](#u363) | `TrackTable.__init__` | `orga/tables/cfp.py` | 2 |
| [U364](#u364) | `SpeakerInformationTable.__init__` | `orga/tables/speaker.py` | 2 |
| [U365](#u365) | `SpeakerTable.value_has_arrived` | `orga/tables/speaker.py` | 2 |
| [U366](#u366) | `SpeakerTable.render_speaker_type` | `orga/tables/speaker.py` | 2 |
| [U367](#u367) | `ReviewTable._raw_score` | `orga/tables/submission.py` | 2 |
| [U368](#u368) | `RecoverView.dispatch` | `orga/views/auth.py` | 2 |
| [U369](#u369) | `CfPTextDetail.form_valid` | `orga/views/cfp.py` | 2 |
| [U370](#u370) | `QuestionView.target_tables` | `orga/views/cfp.py` | 2 |
| [U371](#u371) | `AccessCodeView.get_context_data` | `orga/views/cfp.py` | 2 |
| [U372](#u372) | `EventReviewSettings.scores_formset` | `orga/views/event.py` | 2 |
| [U373](#u373) | `TableExportView.get_queryset` | `orga/views/exports.py` | 2 |
| [U374](#u374) | `TableExportView.table_picker_form` | `orga/views/exports.py` | 2 |
| [U375](#u375) | `ExportDownloadMixin.get_async_download_filename` | `orga/views/exports.py` | 2 |
| [U376](#u376) | `ReviewDashboard.can_accept_submissions` | `orga/views/review.py` | 2 |
| [U377](#u377) | `BulkReview._build_row` | `orga/views/review.py` | 2 |
| [U378](#u378) | `SpeakerDetail.mails` | `orga/views/speaker.py` | 2 |
| [U379](#u379) | `SpeakerInvite.get_object` | `orga/views/speaker.py` | 2 |
| [U380](#u380) | `SubmissionDelete.action_object_name` | `orga/views/submission.py` | 2 |
| [U381](#u381) | `UserForm.__init__` | `person/interfaces/forms/auth.py` | 2 |
| [U382](#u382) | `SpeakerProfileForm.clean_locale` | `person/interfaces/forms/profile.py` | 2 |
| [U383](#u383) | `ProfilePictureMixin.avatar_url` | `person/models/picture.py` | 2 |
| [U384](#u384) | `validate_username` | `person/models/user.py` | 2 |
| [U385](#u385) | `User.get_initials` | `person/models/user.py` | 2 |
| [U386](#u386) | `active_schedule_pks` | `schedule/domain/room.py` | 2 |
| [U387](#u387) | `Schedule.previous_schedule` | `schedule/models/schedule.py` | 2 |
| [U388](#u388) | `TalkSlot.event` | `schedule/models/slot.py` | 2 |
| [U389](#u389) | `TalkSlot.frab_slug` | `schedule/models/slot.py` | 2 |
| [U390](#u390) | `talks_for_event` | `submission/domain/queries/submission.py` | 2 |
| [U391](#u391) | `recalculate_event_scores` | `submission/domain/review.py` | 2 |
| [U392](#u392) | `propagate_default_duration` | `submission/domain/submission_type.py` | 2 |
| [U393](#u393) | `question_scope_filters` | `submission/interfaces/filters.py` | 2 |
| [U394](#u394) | `ResourcesFilter.filter` | `submission/interfaces/filters.py` | 2 |
| [U395](#u395) | `_locale_choices` | `submission/interfaces/filters.py` | 2 |
| [U396](#u396) | `CfP.tag_limits` | `submission/models/cfp.py` | 2 |
| [U397](#u397) | `SubmissionType.default_duration_display` | `submission/models/type.py` | 2 |
| [U398](#u398) | `reviewer_can_create_tags` | `submission/rules.py` | 2 |
| [U399](#u399) | `can_be_removed` | `submission/rules.py` | 2 |
| [U400](#u400) | `can_view_reviewer_names` | `submission/rules.py` | 2 |

## Đặc tả

<a id="u001"></a>

### U001 `SpeakerProfileForm.__init__`
`person/interfaces/forms/profile.py:31-150` · phương thức · CC 38

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | có 1 ngôn ngữ; > 1 ngôn ngữ |
| `instance` | kwargs | `SpeakerProfile` hoặc `None` | không có; mới; đã lưu (có / không có tên, ảnh, tiểu sử, tài khoản) |
| `name` | tham số | str hoặc `None` | — |
| `with_email`, `essential_only`, `is_orga` | tham số | bool | True; False |
| ngôn ngữ tài khoản | DB | str | thuộc / không thuộc ngôn ngữ sự kiện |
| cấu hình trường CfP | DB | dict | có; không |
| tiểu sử ở hồ sơ khác của người dùng | DB | list | rỗng; có |
| dữ liệu gắn | tham số | — | không; hợp lệ; lỗi ở `availabilities` |

**Output**: form hồ sơ diễn giả

| Điều kiện | Kết quả |
|---|---|
| Trường `name` | Giá trị đầu: tên hồ sơ, không có thì `name`, không có thì tên tài khoản; khóa khi chỉ đọc |
| Có `with_email`, có `instance`, không `essential_only` | Có trường email; tài khoản có email thì làm placeholder và gợi ý "để trống để dùng email tài khoản" |
| Còn lại | Không có trường email |
| `is_orga`, không `essential_only`, có `instance`, sự kiện > 1 ngôn ngữ | Có trường ngôn ngữ; lựa chọn đầu "Automatic (<ngôn ngữ tài khoản, không hợp lệ thì của sự kiện>)" |
| Còn lại | Không có trường ngôn ngữ |
| Có trường ảnh | Gắn tài khoản, ảnh hiện tại (chỉ khi hồ sơ đã lưu), chỉ cho tải lên nếu `is_orga` |
| Có cấu hình trường | Sắp thứ tự trường theo cấu hình |
| Không | Đặt nhãn trường theo CfP |
| Có tài khoản, không `is_orga`, không chỉ đọc, tiểu sử trống, có tiểu sử ở hồ sơ khác | Ô tiểu sử kèm gợi ý từ hồ sơ khác |
| Không `is_orga` | Không có trường ghi chú nội bộ |
| Dữ liệu gắn có lỗi ở `availabilities` | Dữ liệu lịch rảnh bị thay bằng giá trị ban đầu |

---

<a id="u002"></a>

### U002 `copy_event_data`
`event/domain/event.py:153-336` · hàm · CC 33

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | sự kiện đích; có / chưa có phòng |
| `source` | tham số | `Event` | sự kiện nguồn với cấu hình và dữ liệu |
| `skip_attributes` | tham số | tập tên thuộc tính hoặc `None` | — |
| `teams` | tham số | iterable `Team` | rỗng; có (giới hạn track có / không trong nguồn) |
| dữ liệu nguồn | DB | — | liên kết, mẫu thư (tự tạo / không), loại bài (có loại mặc định), track, tag, phòng (hiển thị / ẩn) và lịch rảnh, câu hỏi và lựa chọn, thông tin diễn giả, giai đoạn review (có / không có ngày), hạng mục điểm, cài đặt (giá trị `file://` / khác), tùy chọn người dùng, CfP |

**Output** (sự kiện đích được ghi đè)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | 14 thuộc tính cấu hình (ngôn ngữ, màu, múi giờ, email, plugin, cờ tính năng, các nhóm cài đặt, văn bản trang chủ / nổi bật) được chép, trừ thuộc tính trong `skip_attributes` |
| Luôn luôn | Chép liên kết bổ sung, track, tag, câu hỏi (kèm lựa chọn, track, loại bài theo bản mới), thông tin diễn giả, tùy chọn người dùng |
| Luôn luôn | Mẫu thư của đích bị xóa; chép mẫu thư không tự tạo của nguồn |
| Luôn luôn | Loại bài của đích (trừ loại mặc định) bị xóa; chép loại bài của nguồn; loại mặc định của nguồn thành mặc định của đích, loại mặc định cũ bị xóa |
| Có `teams` | Mỗi nhóm được thêm sự kiện đích; giới hạn track được ánh xạ sang track mới (track không ánh xạ được bị bỏ) |
| Đích chưa có phòng | Chép các phòng hiển thị của nguồn và lịch rảnh, dời theo độ lệch ngày bắt đầu |
| Luôn luôn | Giai đoạn review của đích bị xóa; chép từ nguồn, ở trạng thái không kích hoạt, ngày (nếu có) dời theo độ lệch |
| Luôn luôn | Hạng mục điểm của đích bị xóa; chép từ nguồn kèm điểm và track |
| Luôn luôn | Chép cài đặt trừ giá trị `file://`; chép dữ liệu CfP (trừ `skip_attributes`) |
| Luôn luôn | Gửi tín hiệu sao chép sự kiện kèm các bảng ánh xạ; khởi tạo phần còn thiếu của sự kiện đích |
| Câu hỏi / thông tin tham chiếu track hoặc loại không được chép | `KeyError` |

---

<a id="u003"></a>

### U003 `SubmissionOrgaForm.__init__`
`submission/interfaces/forms/submission.py:320-417` · phương thức · CC 30

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | có / không có tag; có / không có track hoạt động; 1 / nhiều ngôn ngữ nội dung; tính năng `present_multiple_times` bật / tắt |
| `anonymise` | tham số | bool | False; True |
| `instance` | kwargs | `Submission` hoặc `None` | mới; đã lưu (trạng thái được chấp nhận / khác; có / không có slot trong lịch nháp); dữ liệu ẩn danh có / không |
| `initial` | kwargs | dict hoặc `None` | — |
| loại bài của sự kiện | DB | — | 1; nhiều |

**Output**: form bài phía ban tổ chức

| Điều kiện | Kết quả |
|---|---|
| Bài đã lưu có slot trong lịch nháp | Giá trị đầu `room`, `start`, `end` lấy từ slot sớm nhất |
| `anonymise` | Giá trị đầu mỗi trường: giá trị ẩn danh nếu khác rỗng, không thì giá trị gốc, không thì `""`; form gắn với bài trống mới |
| Bài mới, không `anonymise` | Có trường `state` (bỏ lựa chọn `DRAFT`, mặc định `SUBMITTED`) |
| Còn lại | Không có trường `state` |
| Bài mới (gồm cả chế độ `anonymise`) hoặc ở trạng thái được chấp nhận | Thêm trường `room` (phòng hiển thị), `start`, `end` (không bắt buộc) |
| Sự kiện không có tag | Không có trường `tags`; có tag thì `tags` không bắt buộc, chỉ tag của sự kiện |
| Tính năng `present_multiple_times` tắt | Không có `slot_count` |
| Không có track hoạt động | Không có `track`; có thì chỉ track của sự kiện |
| 1 ngôn ngữ nội dung | Không có `content_locale`; nhiều thì lựa chọn là ngôn ngữ nội dung |
| Thời lượng không bắt buộc và > 1 loại bài | Thêm gợi ý thời lượng mặc định |
| Luôn luôn | Loại bài chỉ của sự kiện; tóm tắt 2 dòng; cấu hình trường đăng ký khán giả (U067) |

**Tùy chọn**

- `anonymise=True` mà không có `instance` gây lỗi thuộc tính.
- Giá trị ẩn danh rỗng / `False` / `0` bị coi như không có.

---

<a id="u004"></a>

### U004 `build_widget_data`
`schedule/interfaces/widget.py:9-145` · hàm · CC 29

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | `Schedule` | — |
| `all_talks` | tham số | bool | False (chỉ slot hiển thị); True (mọi slot) |
| `filter_updated` | tham số | datetime hoặc `None` | `None`; có |
| `all_rooms` | tham số | bool | False; True |
| `include_blockers` | tham số | bool | False (bỏ slot chặn); True |
| tính năng `attendee_signup` | DB | bool | — |
| CfP yêu cầu `do_not_record` / ảnh | DB | bool | — |
| mỗi slot | DB | `TalkSlot` | có / không có phòng; giờ nghỉ; bài có thời lượng hoặc đủ giờ đầu–cuối; bài không có cả hai |
| mỗi diễn giả | DB | — | có / không có ảnh |

**Output**: dict `{talks, version, schedule_id, timezone, event_start, event_end, tracks, tags, rooms, speakers}`

| Điều kiện | Kết quả |
|---|---|
| Bài không có thời lượng và thiếu giờ đầu hoặc cuối | Không đưa vào `talks` |
| Bài | `talks` có `{code, id, title, abstract, speakers (mã), track, start, end, room, duration, updated, content_locale, content_lang, tags}` |
| — `all_talks` | Thêm `state` |
| — CfP yêu cầu `do_not_record` | Thêm `do_not_record` |
| — Bật `attendee_signup` | Thêm `signup_status` |
| Giờ nghỉ / slot khác | `talks` có `{id, title (mô tả), start, end, room, slot_type}` |
| `tracks` | Track của các bài đưa vào (bỏ `None`), sắp theo vị trí: `{id, name, description, color}` |
| `tags` | Tag công khai của các bài, sắp theo tên không phân biệt hoa thường: `{id, name, color}` |
| `rooms` | Phòng có slot (mọi phòng của lịch nếu `all_rooms`), theo thứ tự phòng của lịch: `{id, name, description}` |
| `speakers` | Diễn giả của các bài: `{code, name, avatar, avatar_thumbnail_default, avatar_thumbnail_tiny}`; ảnh chỉ có khi CfP yêu cầu ảnh (thumbnail chỉ khi có ảnh), còn lại `None` |

---

<a id="u005"></a>

### U005 `_deserialize_changes`
`schedule/domain/changes.py:63-163` · hàm · CC 28

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `serialized` | tham số | dict (dạng của U081) | danh sách rỗng / có |
| mã bài | serialized | str hoặc `None` | có trong sự kiện; không có; `None` |
| id slot | serialized | int | tồn tại; không |
| id phòng cũ / mới | serialized | int hoặc `None` | có trong sự kiện; không; `None` |
| giờ cũ / mới | serialized | str ISO hoặc `None` | — |
| `event` | tham số | `Event` | — |

**Output**: dict thay đổi với đối tượng thật

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Giữ `count`, `action` |
| Slot mới / hủy tìm thấy | Đưa slot vào danh sách; gắn bài nếu tìm thấy theo mã |
| Slot mới / hủy không tìm thấy | Bỏ qua |
| Mục đổi có bài tìm thấy | `{submission, old_start, new_start (datetime hoặc None), old_room, new_room (Room hoặc None), new_info, new_slot (hoặc None)}` |
| Mục đổi không có bài | Bỏ qua |

---

<a id="u006"></a>

### U006 `ReviewTable.__init__`
`orga/tables/submission.py:606-709` · phương thức (khởi tạo) · CC 27

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event`, `user` | tham số (`kwargs`) | `Event`, `User` hoặc rỗng | thiếu một; đủ |
| `aggregate_method` | tham số / DB | str hoặc `None` | `None` (lấy từ cài đặt review, không có sự kiện thì `mean`); `median`; `mean` |
| `can_see_all_reviews`, `is_reviewer`, `can_view_speakers`, `can_accept_submissions` | tham số / quyền DB | bool hoặc `None` | `None` (tự tính); True; False |
| `independent_categories` | tham số / DB | list hoặc `None` | rỗng; có hạng mục độc lập đang bật |
| bài ở trạng thái `SUBMITTED` | DB | — | có; không |
| `for_export`, bộ lọc `tags` | self | — | đang xuất / không; lọc tag / không |

**Output** (cột của bảng)

| Điều kiện | Kết quả |
|---|---|
| Quyền là `None` | Tự tính: xem mọi review (quyền `list_all_review`); là người review (quyền tạo review hoặc đã có review); xem diễn giả (quyền xem danh sách diễn giả); chấp nhận bài (quyền chấp nhận/từ chối và có bài `SUBMITTED`); thiếu sự kiện/người dùng thì False |
| Mỗi hạng mục độc lập | Thêm cột `independent_score_<pk>` |
| Được chấp nhận bài | Thêm cột `actions` (không sắp xếp, không xuất) |
| Xem mọi review và `median` | Ẩn `mean_score` |
| Xem mọi review và khác `median` | Ẩn `median_score` |
| Không xem mọi review | Ẩn cả `mean_score` và `median_score` |
| Không là người review | Ẩn `user_score` |
| Không xem diễn giả | Ẩn `speakers` |
| Không xuất và không lọc theo tag | Ẩn `tags` |

---

<a id="u007"></a>

### U007 `form_media`
`common/templatetags/form_media.py:32-93` · hàm (tag template) · CC 26

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| khóa `__form_media_only_once` | ngữ cảnh | bool | đã có (tag đã chạy); chưa |
| các mục trong ngữ cảnh | ngữ cảnh | — | formset (có form / rỗng); form; `Media`; list/set form (tên `extra_forms` / tên khác); list rỗng; list phần tử không phải form; giá trị khác |
| `always_base` | tham số | bool | True; False |
| `table_media` | tham số | bool | True; False |
| `table`, `filterset` | ngữ cảnh | — | có / không; bảng có `filterset`, `configuration_form`, `exportable` |
| `extra_js`, `extra_css` | tham số | str phẩy ngăn cách hoặc rỗng | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tag đã chạy trong ngữ cảnh | `""` |
| Còn lại | `forms.Media` gộp; đánh dấu ngữ cảnh đã chạy |
| Formset có form | Cộng media của form đầu, thêm media chuẩn của form và formset |
| Formset rỗng | Cộng media của form mẫu (lỗi bị bỏ qua), thêm media chuẩn |
| Form / `Media` | Cộng media |
| List form tên `extra_forms` | Cộng media mọi form trong list |
| List form tên khác | Cộng media của phần tử đầu |
| `always_base`, hoặc media có JS / CSS | Thêm media form chuẩn vào đầu |
| `table_media` và có `filterset` (ngữ cảnh hoặc bảng) | Cộng media bộ lọc |
| `table_media` và có bảng | Cộng media bảng; media form cấu hình nếu có; media form xuất và form cột nếu bảng xuất được |
| `extra_js` | Mỗi file thêm thành script `defer` |
| `extra_css` | Mỗi file thêm vào nhóm CSS `all` |

---

<a id="u008"></a>

### U008 `SubmissionContent.form_valid`
`orga/views/submission.py:674-746` · phương thức · CC 26

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form bài | bài mới; bài đã có (có / không thay đổi) |
| form diễn giả mới | self | form hoặc `None` | không có; hợp lệ (có / không có dữ liệu diễn giả); không hợp lệ |
| form câu hỏi | self | form | hợp lệ (có / không thay đổi); không hợp lệ |
| formset tài nguyên | self | formset hoặc `None` | không có; hợp lệ (có / không thay đổi); không hợp lệ |
| thông tin lịch của form | form | dict hoặc `None` | có; không |
| tạo bài | — | — | thành công; `SubmissionError` |
| thêm diễn giả | — | — | thành công; `SendMailException` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form diễn giả không hợp lệ | Hiển thị lại form |
| Form câu hỏi không hợp lệ | Thông báo lỗi lưu; hiển thị lại trang |
| Bài đã có, formset không hợp lệ | Thông báo lỗi lưu; hiển thị lại trang |
| Bài mới, tạo lỗi | Thông báo lỗi; hiển thị lại form; không lưu gì thêm |
| Bài mới, thành công | Tạo bài (kèm tag); chuyển hướng tới trang thành công |
| — Có dữ liệu diễn giả | Thêm diễn giả vào bài; lỗi gửi thư thì báo lỗi nhưng vẫn tiếp tục |
| Bài đã có | Lưu bài; lưu formset tài nguyên nếu có |
| — Có thay đổi ở form / câu trả lời / formset | Ghi nhật ký `pretalx.submission.update` kèm dữ liệu cũ và mới |
| Luôn luôn (khi lưu thành công) | Có thông tin lịch thì đặt slot trong lịch nháp; lưu câu trả lời; có thông báo theo hành động thì báo thành công |

---

<a id="u009"></a>

### U009 `SubmitWizard.dispatch`
`cfp/views/wizard.py:50-112` · phương thức · CC 25

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `?access_code=` | request (GET) | str | không có; mã có thật và còn hiệu lực; mã không tồn tại hoặc hết hiệu lực |
| CfP mở không cần mã | cấu hình | bool | True; False |
| giới hạn số bài của người dùng | DB | — | chưa đạt; đã đạt |
| `kwargs["step"]` | URL | str | định danh một bước áp dụng được; bước không áp dụng được hoặc không tồn tại |
| `request.method` | request | str | GET; POST; khác |
| `POST["action"]` | request | str | `"draft"`; khác |
| `?draft=` | request (GET) | str | `"1"` (chỉ có ý nghĩa ở bước `user`); khác |
| bước hiện tại đã hoàn thành | session | bool | dữ liệu bước hợp lệ; chưa |
| còn bước áp dụng được phía sau | cấu hình | bool | có; không (bước cuối) |

**Output** (xét theo thứ tự)

| Điều kiện | Kết quả |
|---|---|
| Không có mã hợp lệ và CfP không mở cho người không có mã | Thông báo "Proposals are closed"; chuyển về trang bắt đầu CfP |
| Người dùng đã đạt giới hạn số bài | Thông báo lỗi giới hạn; chuyển về danh sách bài của người dùng |
| Bước trên URL không nằm trong các bước áp dụng được (và bước cuối của flow là bước áp dụng được) | `Http404` |
| POST, lưu nháp (`action=draft`, hoặc bước `user` có `?draft=1`), bước chưa hoàn thành | Trang của bước kèm lỗi form |
| POST, lưu nháp, bước đã hoàn thành | Hoàn tất ở chế độ nháp (U040) với các bước đứng trước, bước hiện tại và bước `user` |
| GET, hoặc còn bước phía sau, hoặc bước chưa hoàn thành | Phản hồi của bước (trang form hoặc chuyển sang bước sau) |
| POST ở bước cuối, đã hoàn thành | Hoàn tất nộp bài (U040) |
| Có mã hợp lệ | Mã được gắn vào `request.access_code` cho các bước dùng |

**Tùy chọn**
- Toàn bộ thao tác chạy trong một transaction.
- Ghi chú: nếu bước trên URL không áp dụng được và bước cuối của flow cũng không áp dụng được, không có 404 và bước cuối được dùng để xử lý request.

---

<a id="u010"></a>

### U010 `change_row`
`common/templatetags/history.py:63-141` · hàm (tag template) · CC 25

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| sự kiện | ngữ cảnh (request) | `Event` hoặc rỗng | có (dùng ngôn ngữ sự kiện); không (ngôn ngữ hiện tại) |
| `field` | tham số | str | tên trường |
| `change` | tham số | dict (U022) | có `question`; có `label`; có `old_display` / `new_display`; trường model / form là boolean; có lựa chọn; giá trị list / tuple; giá trị dict đa ngôn ngữ; giá trị khác; trường file |
| `log.content_object` | tham số | đối tượng | có / không có `get_<field>_display` |

**Output**: dict `{rows, field}`

| Điều kiện | Kết quả |
|---|---|
| Có câu hỏi | Nhãn = nội dung câu hỏi |
| Không câu hỏi | Nhãn = `label`, không có thì tên trường; viết hoa chữ đầu |
| Có `old_display` / `new_display` | Một dòng; giá trị hiển thị lấy từ đó (thiếu bên nào thì dùng giá trị thô) |
| Trường boolean | Một dòng; giá trị hiển thị dạng boolean |
| Có lựa chọn | Một dòng; giá trị hiển thị = nhãn của lựa chọn |
| Giá trị list / tuple | Một dòng; giá trị hiển thị dạng danh sách |
| Đối tượng có `get_<field>_display` | Một dòng; giá trị hiển thị theo hàm đó |
| Giá trị dict | Một dòng cho mỗi ngôn ngữ (hợp hai bên), có `language` và `diff_data`; bên không phải dict được gói vào ngôn ngữ duy nhất của bên kia hoặc ngôn ngữ hiện tại; dòng đầu có nhãn và `rowspan` = số ngôn ngữ |
| Hai dict đều rỗng | `IndexError` |
| Còn lại | Một dòng có `diff_data`; trường file thì `preformatted` = True và diff dạng định dạng sẵn, còn lại diff Markdown |

---

<a id="u011"></a>

### U011 `TableExportForm.__init__`
`common/forms/exports.py:27-105` · phương thức (khởi tạo) · CC 24

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event`, `user`, `table_class` | tham số | — | — |
| `table` | tham số | bảng hoặc `None` | `None` (tự dựng bảng); bảng đang hiển thị |
| `require_name` | tham số | bool | True; False |
| `can_save` | tham số | bool | True; False |
| `data` (form được gửi) | tham số | dict hoặc không có | không có (form trống); có, kèm / không kèm `save`, `serializer`, `filters` |
| `self.instance` | tham số | cấu hình xuất đã lưu hoặc mới | mới; đã lưu (có định dạng và tùy chọn đã lưu) |
| định dạng xuất của sự kiện | cấu hình | dict định dạng → serializer | mỗi định dạng có các trường tùy chọn riêng |

**Output** (cấu trúc của form)

| Điều kiện | Kết quả |
|---|---|
| `require_name` = False và `can_save` = True | Có thêm ô "Save export" |
| `require_name` = True, hoặc form trống, hoặc đang lưu (form được gửi có `save`) | Trường `name` bắt buộc; ngược lại không bắt buộc |
| Luôn luôn | Trường `serializer` liệt kê các định dạng xuất, mặc định là định dạng đã lưu hoặc `csv` |
| Mỗi định dạng | Thêm các trường tùy chọn `<định dạng>_<tên>`. Giá trị đã lưu hợp lệ dùng làm giá trị khởi tạo |
| Form được gửi, trường tùy chọn của định dạng không được chọn | Trường đó không bắt buộc |
| `table` = `None` hoặc form được gửi | Dựng bộ lọc; dùng giá trị mặc định của bộ lọc khi dữ liệu đến từ trang danh sách hoặc là cấu hình mới |
| Có `table` và form trống | Không dựng bộ lọc |
| Luôn luôn | Xác định cột xuất (U030), thứ tự (U184) và form chọn cột |

---

<a id="u012"></a>

### U012 `bulk_create_drafts`
`mail/domain/queue.py:62-151` · hàm · CC 24

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template` | tham số | `MailTemplate` | — |
| `recipients` | tham số | list dict | rỗng; mỗi phần tử có `speaker_id` hoặc `user_id`, có / không có `submission_id`, `slot_id` |
| diễn giả, bài, slot | DB | — | thuộc sự kiện của mẫu / không tìm thấy |
| render mẫu | — | — | thành công; `SendMailException` |
| `progress` | tham số | hàm hoặc `None` | — |

**Output**: `(danh sách thư đã lưu, số lần render lỗi)`

| Điều kiện | Kết quả |
|---|---|
| Có `progress` | Gọi `progress(i, tổng)` cho mỗi người nhận |
| Không tìm được diễn giả | Bỏ qua người nhận |
| Ngôn ngữ thư | Ngôn ngữ của diễn giả, hoặc ngôn ngữ email của bài nếu có bài |
| Render lỗi | Tăng số lỗi, bỏ qua |
| Nhiều người nhận cùng (diễn giả, tiêu đề, nội dung) | Gộp thành 1 thư, gắn mọi bài liên quan |
| Luôn luôn | Lưu các thư nháp trong một transaction (U077); chỉ thư được lưu nằm trong kết quả |

---

<a id="u013"></a>

### U013 `WriteSessionMailForm.clean`
`mail/interfaces/forms/compose.py:169-248` · phương thức · CC 24

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bộ lọc bài | form | — | có; không |
| `submissions` (mã bài chọn thêm) | form | list | rỗng; có |
| `speakers` (diễn giả chọn thêm) | form | list | rỗng; có |
| lịch hiện tại | DB | `Schedule` hoặc rỗng | có (bài có / không có slot hiển thị); không |
| `managed_recipients` | form | str | `exclude`; `only`; khác |
| email của diễn giả | DB | — | có; không |

**Output**: dữ liệu đã làm sạch, kèm các danh sách trên form

| Điều kiện | Kết quả |
|---|---|
| Không bộ lọc, không bài, không diễn giả | `ValidationError` "Please select at least one filter or specific proposals/speakers as recipients." |
| Bài (lọc ∪ chọn thêm) có slot hiển thị trong lịch hiện tại | Mỗi slot × mỗi diễn giả là một người nhận `{submission, slot, speaker}` |
| Bài không có slot | Mỗi diễn giả là một người nhận `{submission, speaker}` |
| Diễn giả chọn thêm | Mỗi người một mục `{speaker}` |
| `exclude` | Chỉ giữ diễn giả có tài khoản |
| `only` | Chỉ giữ diễn giả không có tài khoản |
| Diễn giả không có email | Vào `unreachable_recipients` (mỗi người một lần) |
| Luôn luôn | Tính thêm cảnh báo placeholder cần bài và placeholder liên kết tài khoản |

---

<a id="u014"></a>

### U014 `ScheduleData.data`
`schedule/interfaces/exporters.py:64-147` · thuộc tính (cached) · CC 23

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `with_accepted` | self | bool | True (mọi slot); False (chỉ slot hiển thị) |
| `talks_filter` | self | `Q` hoặc `None` | — |
| `with_breaks` | self | bool | True; False |
| `with_resources`, `with_tags`, tính năng `attendee_signup` | self / DB | bool | (chỉ ảnh hưởng dữ liệu nạp kèm) |
| khoảng ngày sự kiện | DB | — | 1 ngày; nhiều ngày |
| mỗi slot | DB | `TalkSlot` | thiếu giờ / phòng; giờ nghỉ; bài; bắt đầu trước 3 giờ sáng (ngày đầu / ngày khác); ngoài khoảng ngày |
| phòng | DB | — | có / không có vị trí |

**Output**: danh sách ngày `{index, start, end, first_start, last_end, rooms}`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Một mục cho mỗi ngày của sự kiện; `start` = giờ bắt đầu ngày, `end` = 1 phút trước giờ bắt đầu ngày hôm sau |
| Slot thiếu giờ hoặc phòng | Bỏ qua |
| Giờ nghỉ, không `with_breaks` | Bỏ qua |
| Bắt đầu trước 3 giờ sáng, không phải ngày đầu | Tính vào ngày hôm trước |
| Ngày không thuộc sự kiện | Bỏ qua |
| Còn lại | Thêm vào phòng của ngày (phòng mới gồm id, guid, tên, mô tả, vị trí); cập nhật `first_start` sớm nhất, `last_end` muộn nhất |
| `rooms` | Danh sách phòng sắp theo vị trí, không có vị trí thì theo id |

---

<a id="u015"></a>

### U015 `nav_typeahead`
`orga/views/typeahead.py:83-224` · hàm view · CC 22

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `query` | request (GET) | str | rỗng; 1–2 ký tự; ≥ 3 ký tự; có ký tự cần escape JSON (`"`, `\`) |
| `organiser` | request (GET) | id hoặc thiếu | thiếu; tổ chức người dùng thuộc về; khác |
| `page` | request (GET) | str số nguyên | thiếu (1); số nguyên ≥ 1; ≤ 0; không phải số (về 1) |
| người dùng | request | `User` | email / tên chứa `query` hay không; là quản trị viên hay không; có quyền sửa bài ở sự kiện nào không |
| dữ liệu | DB | — | số kết quả quanh mốc `offset + 20` |

**Output**: `JsonResponse`

| Điều kiện | Kết quả |
|---|---|
| `query` rỗng | `{"results": ≤ 5 sự kiện mới nhất, "has_more_events": (có > 5), "pagination": {"more": false}}` |
| Còn lại | `{"results": [...], "pagination": {"more": tổng ≥ offset + 20}}` |
| — Thứ tự nhóm | Người dùng hiện tại (nếu email / tên chứa `query`), tổ chức, sự kiện, bài, tài khoản (quản trị), diễn giả; mỗi nhóm một trang 20 mục theo `page` |
| — Tổ chức | Tổ chức người dùng thuộc về, tên / slug chứa `query` (hoặc đúng `organiser` khi người dùng khớp) |
| — Sự kiện | Sự kiện người dùng có quyền, khớp tên / slug / tên miền / tổ chức |
| — Bài, diễn giả | Chỉ khi `query` ≥ 3 ký tự; bài chỉ ở sự kiện người dùng được sửa bài; diễn giả phải có bài |
| — Tài khoản | Chỉ khi người dùng là quản trị viên |
| — Người dùng khớp và có `organiser` hợp lệ | Tổ chức đó đứng ở vị trí thứ hai |
| — Mục khớp chính xác | Đứng trước các mục khác; khóa `exact` bị xóa khỏi kết quả |

**Tùy chọn**

- Biên phân trang: tổng đúng bằng `offset + 20` vẫn cho `more = true`.
- `page ≤ 0` cho offset âm, kết quả cắt lát không đúng trang (mã không chặn).

---

<a id="u016"></a>

### U016 `TablePreferencesForm.__init__`
`common/forms/tables.py:25-90` · phương thức (khởi tạo) · CC 21

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table` | tham số | bảng hoặc rỗng | rỗng; có bảng |
| các cột của bảng | tham số | dict | mỗi cột: cấu hình được / không (U230); hiển thị / ẩn; sắp xếp được / không; kiểu số / không |
| `export` | tham số | bool | True (form cho xuất dữ liệu); False |
| `selected` | tham số | list tên cột hoặc `None` | `None` (dùng trạng thái hiển thị của cột); danh sách cụ thể |
| `ordering` | tham số | list hoặc `None` | `None` (dùng thứ tự hiện tại của bảng); danh sách tên cột, có thể có tiền tố `-` |
| cột mặc định của bảng | tham số | list hoặc không có | `default_columns`; `Meta.fields`; không có |

**Output** (trạng thái của form)

| Điều kiện | Kết quả |
|---|---|
| Không có bảng | `ValueError` "No table provided to TablePreferencesForm" |
| Cột không cấu hình được | Không xuất hiện ở đâu |
| `selected` = `None` | Cột đang hiển thị vào `shown_columns`, còn lại vào `hidden_columns` |
| `selected` là danh sách | Cột có trong danh sách vào `shown_columns` (sắp theo thứ tự trong danh sách), còn lại vào `hidden_columns` |
| Luôn luôn | `hidden_columns` sắp theo thứ tự gốc của bảng; mỗi cột có `name`, `label`, `order` |
| Cột sắp xếp được | Vào `sort_choices` (sắp theo nhãn), kèm cờ `numeric` |
| `ordering` = `None` | `sort_levels` lấy từ thứ tự hiện tại của bảng |
| `ordering` là danh sách | Mỗi phần tử thành `{column, direction}`; tiền tố `-` là `desc`, không có là `asc` |
| Luôn luôn | `sort_levels` chỉ giữ cột sắp xếp được, tối đa `MAX_SORT_LEVELS` mức |
| Luôn luôn | `default_columns` = cột mặc định của bảng, nếu không có thì `Meta.fields`, nếu không có thì các cột đang hiển thị; chỉ giữ tên cột có trong form |

---

<a id="u017"></a>

### U017 `render_diff`
`common/text/diff.py:88-155` · hàm · CC 20

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `old_value`, `new_value` | tham số | bất kỳ | `None`; `""`; chuỗi (có / không có Markdown); không phải chuỗi (số, list, …) |
| `threshold` | tham số | int hoặc `None` | `None`; cả hai chuỗi ngắn hơn ngưỡng; ít nhất một chuỗi dài bằng / hơn ngưỡng |
| `markdown` | tham số | bool | True; False |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Hai giá trị đều là chuỗi khác rỗng và (không có ngưỡng hoặc một chuỗi đạt ngưỡng) | `is_diff` = True; `old_html` có các đoạn bị xóa bọc `<del>`, `new_html` có các đoạn thêm bọc `<ins>`, đoạn chung được escape (so khác biệt theo từ) |
| — `markdown` và một trong hai chuỗi có Markdown | Hai HTML trên được render Markdown |
| Còn lại | `is_diff` = False |
| — `markdown` = False | Chỉ có `is_diff` |
| — `markdown` = True | Thêm `old_html` / `new_html` (Markdown đã render) cho bên nào có Markdown |

---

<a id="u018"></a>

### U018 `get_mail_context`
`mail/domain/context.py:85-121` · hàm · CC 20

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `safe_extra_context` | tham số | dict hoặc rỗng | rỗng; giá trị kiểu cho phép (có `UrlString`); kiểu không cho phép |
| `**kwargs` | tham số | dict | giá trị `None`; có `submission` không có `slot` (slot của bài có / không có giờ và phòng); có `user` (có / không có tài khoản) |
| placeholder đăng ký | tín hiệu | list | đủ / thiếu ngữ cảnh yêu cầu; cần / không cần tài khoản |

**Output**: `MailContext`

| Điều kiện | Kết quả |
|---|---|
| `safe_extra_context` có giá trị không an toàn | `TypeError` (U242) |
| Luôn luôn | Bỏ tham số `None` |
| Có bài, không có slot, slot của bài có giờ và phòng | Thêm `slot` vào ngữ cảnh |
| Placeholder thiếu ngữ cảnh | Không có trong kết quả |
| Placeholder cần tài khoản, người dùng không có tài khoản | Giá trị = `""` |
| Placeholder đủ ngữ cảnh khác | Được đăng ký để render sau |
| Có `safe_extra_context` | Thêm vào giá trị; `UrlString` đổi thành URL đầy đủ đã đánh dấu an toàn |

---

<a id="u019"></a>

### U019 `merge_speaker_profiles`
`person/domain/profile.py:171-244` · hàm · CC 20

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `merged`, `survivor` | tham số | `SpeakerProfile` | — |
| `choices` | tham số | dict | mỗi trường / `picture` / `availability` / `question_<id>`: `merged`; khác; thiếu |
| ghi chú nội bộ hai hồ sơ | DB | str | rỗng / có ở mỗi bên |
| đã đến (`has_arrived`) | DB | bool | mỗi bên True / False |
| ảnh đại diện | DB | — | có / không ở mỗi bên |
| câu trả lời của `merged` | DB | list | `survivor` đã / chưa có câu trả lời cùng câu hỏi |
| vai trò diễn giả của `merged` | DB | list | bài `survivor` đã / chưa có |
| `user` | tham số | `User` hoặc `None` | — |

**Output**: `survivor` đã cập nhật; `merged` bị xóa; ghi nhật ký `pretalx.speaker.merge`

| Điều kiện | Kết quả |
|---|---|
| Trường hồ sơ chọn `merged` | Lấy giá trị của `merged` |
| `merged` có ghi chú nội bộ | Nối vào ghi chú `survivor` (cách hai dòng), hoặc chép nếu `survivor` trống |
| `merged` đã đến, `survivor` chưa | `survivor` đã đến |
| `picture` = `merged` và `merged` có ảnh | `survivor` dùng ảnh của `merged`; ảnh cũ của `survivor` được đánh dấu để dọn |
| Còn lại | Ảnh của `merged` (nếu có) được đánh dấu để dọn |
| `availability` = `merged` | Xóa lịch rảnh `survivor`; chuyển lịch của `merged` sang |
| Còn lại | Xóa lịch rảnh `merged` |
| Câu trả lời: chọn `merged`, hoặc không chọn và `survivor` chưa có | Thay / chuyển câu trả lời sang `survivor` |
| Câu trả lời: còn lại | Xóa câu trả lời của `merged` |
| Vai trò trên bài `survivor` đã có | Xóa vai trò |
| Vai trò khác | Chuyển sang `survivor` |
| Luôn luôn | Chuyển phản hồi và thư đã gửi sang `survivor` |

---

<a id="u020"></a>

### U020 `draw_grid_for_day`
`agenda/views/ascii.py:185-234` · hàm · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `day["rooms"]` | tham số | list dict `{name, talks}` | không phòng nào có bài; có bài |
| `day["first_start"]`, `day["last_end"]` | tham số | datetime, tùy chọn | có; không có (tự tính từ các bài) |
| `talk.start`, `talk.local_end` | tham số | datetime | các bài trong ngày |
| `col_width` | tham số | int, mặc định 20 | độ rộng cột |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bài nào trong mọi phòng | `None` |
| Có bài | Chuỗi nhiều dòng. Dòng 1: 8 khoảng trắng + `"| "` + tên các phòng (đệm đến `col_width - 2`, ngăn bởi `" | "`). Sau đó mỗi mốc 5 phút từ giờ bắt đầu đến giờ kết thúc là một dòng do `draw_dt_line` vẽ; các mốc :00 và :30 có nhãn giờ |
| Thiếu `first_start` / `last_end` | Dùng giờ bắt đầu sớm nhất / giờ kết thúc muộn nhất của các bài |

**Tùy chọn**
- Ghi chú: nếu hai bài chồng nhau trong cùng phòng, mỗi mốc chỉ lấy bài đầu tiên thỏa điều kiện.

---

<a id="u021"></a>

### U021 `ApiPermission._has_permission`
`api/permissions.py:29-85` · phương thức · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.auth` (token) | request | `UserApiToken` hoặc `None` | có token; không có |
| `request.event` | request | `Event` hoặc `None` | có; không |
| `request.organiser` | request | `Organiser` hoặc `None` | có; không |
| `token.all_events`, `token.limit_events` | DB | bool, tập sự kiện | token dùng cho mọi sự kiện; chỉ một số sự kiện (có / không chứa sự kiện đang truy cập) |
| vai trò người dùng | DB | — | chỉ là reviewer và không được xem tên diễn giả; trường hợp khác |
| các sự kiện của tổ chức | DB | tập sự kiện | không có sự kiện; token bao phủ hết; còn sự kiện chưa bao phủ |
| `view.endpoint`, `view.action` | self (view) | str | có / không có endpoint; hành động (`log` được coi như `retrieve`) |
| quyền endpoint của token | DB | bool | có; không |
| `view.detail`, `obj` | tham số | bool, đối tượng | endpoint chi tiết chưa có đối tượng; trường hợp khác |
| `view.permission_map` | self (view) | dict hoặc rỗng | có quyền cho hành động; không có (dùng quyền mặc định của model) |
| quyền người dùng | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có token, có sự kiện, token không dùng cho mọi sự kiện và không chứa sự kiện này | `False` |
| Có token, có sự kiện, người dùng chỉ là reviewer và không được xem tên diễn giả | `False` |
| Có token, không có sự kiện, có tổ chức, token không dùng cho mọi sự kiện, và (tổ chức chưa có sự kiện, hoặc còn sự kiện token chưa bao phủ) | `False` |
| Có token, view có endpoint, token không có quyền với endpoint và hành động này | `False` |
| Endpoint chi tiết nhưng chưa có đối tượng | `True` (DRF sẽ kiểm tra lại khi có đối tượng) |
| Còn lại | Kết quả `user.has_perm(quyền cần thiết, đối tượng quyền)`. Quyền cần thiết lấy từ `permission_map` của view, nếu không có thì lấy quyền mặc định của model theo hành động |

---

<a id="u022"></a>

### U022 `resolve_log_changes`
`common/log.py:193-251` · hàm · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `activitylog.data` | DB | dict hoặc rỗng | rỗng; không có `changes`; có `changes` |
| `activitylog.content_object` | DB | đối tượng hoặc rỗng | rỗng (đã bị xóa); có |
| mỗi thay đổi `{old, new}` | DB | dict | cả hai rỗng; ít nhất một khác rỗng |
| tên khóa của thay đổi | DB | str | `question-<pk>`; trường thuộc form cài đặt của đối tượng (gồm `locales`, `content_locales`); có dấu `.`; tên trường của model (khóa ngoại, nhiều-nhiều, quan hệ ngược, trường thường); không phải trường của model |
| `activitylog.event` | DB | `Event` hoặc rỗng | có (câu hỏi tồn tại / không); không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có dữ liệu, không có `changes`, hoặc đối tượng đã bị xóa | `None` |
| Thay đổi có `old` và `new` đều rỗng | Bỏ qua khóa đó |
| Còn lại | Dict tên khóa → thông tin hiển thị (bản sao của `{old, new}` cộng các khóa dưới đây) |
| `question-<pk>` và câu hỏi tồn tại trong sự kiện | Thêm `question` và `label` = nội dung câu hỏi |
| `question-<pk>` không tìm được câu hỏi | Không thêm nhãn |
| Trường của form cài đặt | Thêm `form_field`, `label` = nhãn của trường; với `locales` / `content_locales` thêm `choices` = mã → tên ngôn ngữ |
| Khóa có dấu chấm | `label` = phần sau dấu chấm cuối, `_` thành khoảng trắng, viết hoa chữ đầu |
| Trường quan hệ ngược / nhiều-nhiều ngược | `label` = tên số nhiều của model liên quan |
| Trường thường | `field` và `label` = tên hiển thị của trường |
| Khóa ngoại | Thêm `old_display`, `new_display` là đối tượng được tham chiếu |
| Nhiều-nhiều | Thêm `old_display`, `new_display` là danh sách đối tượng được tham chiếu |
| Không phải trường của model | `label` = nhãn bổ sung định sẵn cho khóa, nếu không có thì khóa viết hoa chữ đầu |

---

<a id="u023"></a>

### U023 `XLSXSerializer.render`
`common/tables/export.py:249-331` · phương thức · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table.export_name` | tham số | str hoặc rỗng | — |
| dữ liệu `table.as_values()` | tham số | dòng tiêu đề + các dòng | không có dòng dữ liệu; có |
| mỗi ô sau U074 | — | — | `None`; chuỗi URL `http(s)://`; chuỗi có `\n`; chuỗi khác; bool; `datetime` / `date` / `time`; số |
| `file` | tham số | đối tượng ghi được | — |

**Output** (file `.xlsx` được ghi)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Workbook có tiêu đề = `export_name`, tác giả `pretalx`; một sheet; dòng 1 là tiêu đề in đậm, cố định và lặp khi in; in ngang, vừa 1 trang ngang; bộ lọc tự động phủ từ tiêu đề tới dòng cuối |
| Ô `None` | Để trống |
| Chuỗi là URL | Ghi thành liên kết; nếu ghi liên kết lỗi thì ghi chuỗi thường |
| Chuỗi có `\n` | Ghi có định dạng xuống dòng |
| bool | Ô checkbox |
| `datetime` / `date` / `time` | Ô ngày giờ, định dạng `yyyy-mm-dd hh:mm` / `yyyy-mm-dd` / `hh:mm` |
| Số | Ô số |
| Độ rộng nội dung cột > 64 px | Đặt độ rộng cột theo nội dung lớn nhất (tính cả tiêu đề + 16 px), tối đa 500 px |
| Không có dòng dữ liệu | Chỉ có dòng tiêu đề |

---

<a id="u024"></a>

### U024 `check_access_permissions`
`event/validators/organiser.py:9-74` · hàm · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `organiser` | tham số | `Organiser` | — |
| `exclude_team` | tham số | `Team` hoặc `None` | `None`; nhóm cần giả định đã xóa |
| nhóm có thành viên của tổ chức | DB | list | quyền: sửa nhóm, tạo sự kiện, sửa cài đặt tổ chức, sửa cài đặt sự kiện; phạm vi: tất cả sự kiện / giới hạn |
| sự kiện của tổ chức | DB | list | rỗng; có |

**Output**: list cảnh báo `(mã, thông điệp)`

| Điều kiện | Kết quả |
|---|---|
| Không nhóm nào (có thành viên, trừ `exclude_team`) có quyền sửa nhóm | `ValidationError` "There must be at least one team with the permission to change teams, …" |
| Có sự kiện không nhóm nào truy cập được | `ValidationError` "… Currently, nobody has access to <tên sự kiện>." |
| Không nhóm nào có quyền tạo sự kiện | Cảnh báo `no_can_create_events` |
| Không nhóm nào có quyền sửa cài đặt tổ chức | Cảnh báo `no_can_change_organiser_settings` |
| Mỗi sự kiện mà các nhóm truy cập được đều không có quyền sửa cài đặt sự kiện | Cảnh báo `no_can_change_event_settings` kèm tên sự kiện |
| Không vấn đề | `[]` |

---

<a id="u025"></a>

### U025 `missing_questions_for_speaker`
`submission/domain/queries/question.py:137-182` · hàm · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `speaker` | tham số | `SpeakerProfile` | có / không có bài trong `submissions` |
| `submissions` | tham số | QuerySet | — |
| `questions` | tham số | list | câu hỏi bài; câu hỏi diễn giả; đích khác |
| áp dụng của câu hỏi | DB | — | áp dụng / không cho bài (theo loại, track…) |
| câu trả lời | DB | — | không có; có nhưng chưa trả lời; đã trả lời |

**Output**: list câu hỏi còn thiếu (mỗi câu tối đa một lần)

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi bài: có ít nhất một bài áp dụng mà thiếu / chưa trả lời | Có trong kết quả |
| Câu hỏi diễn giả áp dụng cho ít nhất một bài, diễn giả thiếu / chưa trả lời | Có trong kết quả |
| Còn lại (kể cả diễn giả không có bài) | Không có |

---

<a id="u026"></a>

### U026 `InfoStep.done`
`cfp/flow/steps.py:218-287` · phương thức · CC 18

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| dữ liệu bước thông tin | session | dữ liệu form đã lưu | — |
| `draft` | tham số | bool, mặc định False | True (lưu nháp); False (nộp) |
| `request.access_code` | request | mã truy cập hoặc `None` | có; không |
| bài trong form | DB | `Submission` | bài mới; bài đã có ở trạng thái nháp; bài đã có ở trạng thái khác |
| `additional_speaker` | session | list email | rỗng; có email |
| `tags` | session | list tag | rỗng; có tag |
| tài nguyên đính kèm | session | formset | tính năng tài nguyên tắt; bật, formset hợp lệ (mỗi form: xóa / sửa / không đổi); formset không hợp lệ |
| trạng thái xác minh email | DB | enum | chưa xác minh; trạng thái khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có mã truy cập | Gắn mã vào bài (chưa tính là đã dùng mã) |
| Bài mới, `draft` = True | Tạo bài ở trạng thái nháp, người dùng hiện tại là diễn giả, gửi lời mời cho `additional_speaker`, không gửi thư xác nhận nộp bài |
| Bài mới, `draft` = False | Tạo bài ở trạng thái đã nộp, gửi lời mời và thư xác nhận nộp bài |
| Bài đã có ở trạng thái nháp, `draft` = False | Lưu thay đổi và chuyển nháp thành bài đã nộp |
| Bài đã có, trường hợp khác | Lưu thay đổi, gửi lời mời cho các email mới |
| Tài nguyên bật và formset hợp lệ | Xóa tài nguyên được đánh dấu xóa (nếu đã lưu); lưu tài nguyên có thay đổi và gắn vào bài |
| Email chưa xác minh, `draft` = True | Thông báo "Your draft has been saved. Confirm your email address to continue." |
| Email chưa xác minh, `draft` = False | Thông báo "Congratulations, you've submitted your proposal! Confirm your email address to continue." |
| Email đã xác minh, `draft` = True | Thông báo "Your draft was saved. You can continue to edit it as long as the CfP is open." |
| Email đã xác minh, `draft` = False | Thông báo "Congratulations, you've submitted your proposal! You can continue to make changes …" |
| Luôn luôn | `request.submission` được gán bằng bài vừa lưu |

---

<a id="u027"></a>

### U027 `QuestionColumn.value`
`common/tables/columns.py:527-557` · phương thức · CC 18

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu trả lời của dòng | DB (qua bảng) | `Answer` hoặc rỗng | không có; có |
| loại câu hỏi | DB | str | `multiple_choice`; `boolean`; `file`; `date`; `datetime`; `number`; loại khác |
| `answer` | DB | str | ISO hợp lệ / không; số hữu hạn; `NaN` / `Infinity`; không phải số |
| file trả lời | DB | file hoặc rỗng | có; không |
| múi giờ sự kiện | DB | tz | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có câu trả lời | `None` |
| `multiple_choice` | List chuỗi các lựa chọn đã chọn |
| `boolean` | Giá trị bool của câu trả lời |
| `file` không có file | `None` |
| `file` có file | URL tuyệt đối = URL gốc của sự kiện + URL file |
| `date` / `datetime` không phải ISO | Chuỗi câu trả lời, hoặc `None` nếu rỗng |
| `date` hợp lệ | Đối tượng `date` |
| `datetime` hợp lệ không có múi giờ | `datetime` gắn múi giờ sự kiện |
| `datetime` hợp lệ có múi giờ | `datetime` giữ nguyên |
| `number` là số hữu hạn | `Decimal` |
| `number` không phải số hoặc vô hạn / NaN, và loại khác | Chuỗi câu trả lời, hoặc `None` nếu rỗng |

---

<a id="u028"></a>

### U028 `get_talk_warnings`
`schedule/domain/warnings.py:20-135` · hàm · CC 18

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `talk` | tham số | `TalkSlot` | đủ giờ, bài, phòng; thiếu một trong số đó |
| `schedule` dùng lịch rảnh phòng | tham số | bool | True; False |
| lịch rảnh phòng (`room_avails` hoặc của phòng) | tham số / DB | list | rỗng; có khoảng bao slot; không khoảng nào bao slot |
| trùng phòng (`room_overlap_ids` hoặc truy vấn) | tham số / DB | — | trùng; không |
| `with_speakers` | tham số | bool | True (mặc định); False |
| lịch rảnh mỗi diễn giả | DB | list | rỗng; bao slot; không bao slot |
| trùng lịch mỗi diễn giả (`speaker_overlaps_by_talk` hoặc truy vấn) | tham số / DB | — | trùng; không |

**Output**: list cảnh báo `{type, message, url[, speaker]}`

| Điều kiện | Kết quả |
|---|---|
| Thiếu giờ, bài hoặc phòng | `[]` |
| Luôn luôn | Gồm cảnh báo sức chứa đăng ký (U145) |
| Dùng lịch rảnh phòng, phòng có lịch rảnh không bao slot | `room`: "Room "<tên>" is not available at the scheduled time." |
| Có slot khác cùng phòng chồng giờ | `room_overlap`: "Another session in the same room overlaps with this one." |
| `with_speakers`, diễn giả có lịch rảnh không bao slot | `speaker`: "<tên> is not available at the scheduled time." |
| Diễn giả có slot khác chồng giờ | `speaker`: "<tên> is scheduled for another session at the same time." |

---

<a id="u029"></a>

### U029 `SubmissionsEditView.form_valid`
`cfp/views/user.py:581-630` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form bài đã hợp lệ | có / không có thay đổi |
| `self.formset` | self | formset tài nguyên hoặc rỗng | không có; có và hợp lệ; có và không hợp lệ |
| `self.qform` | self | form câu hỏi | có / không có thay đổi |
| trạng thái bài | DB | enum | nháp; trạng thái khác |
| `POST["action"]` | request | str, mặc định `"submit"` | `"dedraft"`; giá trị khác |
| `self.submission_limit_message` | self | str hoặc rỗng | đã đạt giới hạn số bài; chưa |
| mã truy cập của bài | DB | mã hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Formset có và không hợp lệ | Hiển thị lại trang, không lưu gì |
| Các trường hợp còn lại | Lưu bài, câu trả lời và tài nguyên |
| Bài không phải nháp và có thay đổi ở bài, câu trả lời hoặc tài nguyên | Áp các thay đổi trường; ghi nhật ký `pretalx.submission.update` với dữ liệu cũ và mới; thông báo "đã lưu"; chuyển về trang bài của người dùng |
| Bài là nháp, `action` = `"dedraft"`, đã đạt giới hạn số bài | Thông báo "đã lưu" và thông báo lỗi giới hạn; chuyển về trang bài |
| Bài là nháp, `action` = `"dedraft"`, chưa đạt giới hạn | Chuyển tới trang nộp lại bài (`cfp:event.cfp.restart`), kèm `?access_code=<mã>` nếu bài có mã truy cập |
| Còn lại | Thông báo "đã lưu"; chuyển về trang bài của người dùng |

**Tùy chọn**
- Toàn bộ thao tác chạy trong một transaction.

---

<a id="u030"></a>

### U030 `TableExportForm._get_columns`
`common/forms/exports.py:139-161` · phương thức · CC 17

**Input** (xét theo thứ tự ưu tiên)

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `columns` trong dữ liệu gửi lên | request | list tên cột | có; không có |
| cột của cấu hình đã lưu | DB | list | cấu hình đã lưu; cấu hình mới |
| `self.live_table` | self | bool | xuất từ bảng đang hiển thị; không |
| cột đã lưu trong tùy chọn người dùng | DB | list | có; không |
| các cột của bảng | self | dict | mỗi cột: hiển thị / ẩn; được phép / không được phép xuất; cột `code` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form được gửi có `columns` | Lấy danh sách được gửi |
| Có cấu hình đã lưu | Lấy cột đã lưu |
| Xuất từ bảng đang hiển thị | Lấy các cột đang hiển thị |
| Người dùng có tùy chọn cột | Lấy cột trong tùy chọn |
| Danh sách lấy được rỗng | Dùng cột xuất mặc định của bảng |
| Luôn luôn | Chỉ giữ cột được phép xuất (không bị miễn, không bị loại khỏi xuất, không phải `code`), giữ thứ tự |

---

<a id="u031"></a>

### U031 `EventMiddleware.__call__`
`common/middleware/event.py:59-112` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| đường dẫn | request | str | không khớp URL nào; khớp URL ban tổ chức (`orga`, hoặc plugin dưới `/orga/`); khớp URL `agenda`; dưới `/api/`; khác |
| tên miền | request | str | tên miền chính; tên miền riêng của sự kiện; tên miền không khớp |
| sự kiện từ URL | DB | `Event` hoặc không có | có; không |
| URL của plugin | request | — | plugin ẩn; plugin hiển thị và đã bật cho sự kiện; hiển thị nhưng chưa bật |
| phản hồi từ view | — | — | có / không có header `Access-Control-Allow-Origin` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đường dẫn không khớp URL nào | Gắn sự kiện từ đường dẫn (để hiển thị trang lỗi theo giao diện sự kiện), rồi ném `Resolver404` |
| Cần chuyển hướng theo tên miền | Trả về phản hồi chuyển hướng |
| URL plugin hiển thị nhưng plugin chưa bật cho sự kiện | `Http404` |
| URL ban tổ chức và bước kiểm tra riêng trả về phản hồi | Trả phản hồi đó (đã cập nhật CSP) |
| Có sự kiện | Xử lý request trong phạm vi sự kiện |
| Không có sự kiện | Xử lý request bình thường |
| URL `agenda` thuộc `export`, `event.css`, `widget.messages`, hoặc URL dưới `/api/` (ngoài agenda), và phản hồi chưa có header CORS | Thêm `Access-Control-Allow-Origin: *` |
| Luôn luôn | Gắn vào request: `host`, `port`, `is_orga_url`, `event`, ngôn ngữ đã chọn; cập nhật CSP của phản hồi |

---

<a id="u032"></a>

### U032 `LogMixin.log_action`
`common/models/mixins.py:71-120` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| trạng thái đối tượng | self | — | chưa lưu; khóa chính không phải số nguyên; đã lưu với khóa số |
| `action` | tham số | str | bắt đầu `.` (có / không có `log_prefix`); tên đầy đủ |
| `data` | tham số | dict, giá trị khác, hoặc `None` | `None` / rỗng; dict (có khóa nhạy cảm, giá trị rỗng / không); không phải dict |
| `old_data`, `new_data` | tham số | dict hoặc `None` | cả hai `None`; có, không khác biệt; có khác biệt |
| `person`, `orga`, `content_object` | tham số | — | `content_object` có / không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đối tượng chưa lưu hoặc khóa không phải số | `None`, không ghi |
| `action` bắt đầu `.` và lớp không có tiền tố | `None`, không ghi |
| `action` bắt đầu `.` và có tiền tố | Tên hành động = tiền tố + `action` |
| Có dữ liệu cũ/mới nhưng không khác biệt và không có `data` | `None`, không ghi |
| Có khác biệt | `data["changes"]` = các khác biệt (đã bỏ khóa nhạy cảm) |
| `data` khác rỗng nhưng không phải dict | `TypeError` "Logged data should always be a dictionary, …" |
| Khóa nhạy cảm có giá trị khác rỗng | Giá trị thay bằng `"********"`; giá trị rỗng giữ nguyên |
| Còn lại | Tạo và trả `ActivityLog`: người thực hiện, đối tượng (`content_object` hoặc chính nó), hành động, `data` đã chuẩn hóa JSON, cờ `is_orga_action`, sự kiện |

---

<a id="u033"></a>

### U033 `PretalxTable._apply_ordering`
`common/tables/table.py:435-501` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `queryset` | tham số | QuerySet | — |
| `ordering` | tham số | list chuỗi | rỗng; có trường `-` / không |
| mỗi cột trong `ordering` | self | — | không có trong bảng; cột sắp xếp theo hàm (có ánh xạ hàm); cột có sắp xếp tùy chỉnh (ví dụ cột câu hỏi); cột có `order_by` (khóa có / không có `-`); trường của model; không sắp xếp được |

**Output**: QuerySet

| Điều kiện | Kết quả |
|---|---|
| `ordering` rỗng | `queryset` không đổi |
| Cột không có trong bảng / không sắp xếp được | Bỏ qua |
| Cột sắp xếp theo hàm | Thêm annotation và khóa sắp xếp của cột |
| Cột có sắp xếp tùy chỉnh | Thêm annotation và khóa sắp xếp của cột (U333) |
| Cột có `order_by` | Mỗi khóa đổi chiều theo yêu cầu: giảm dần → có `-`, tăng dần → bỏ `-` |
| Trường của model | Thêm tên trường, có `-` nếu giảm dần |
| Có ít nhất một khóa | Queryset sắp theo các khóa trên rồi `pk` (một lần gọi) |
| Không có khóa nào | Queryset không đổi thứ tự |

---

<a id="u034"></a>

### U034 `etag_cache_page`
`common/views/cache.py:87-137` · hàm · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `timeout`, `server_timeout` | tham số | int | `server_timeout` rỗng (dùng `timeout`); có |
| `key_prefix` | tham số | str hoặc hàm | — |
| ETag yêu cầu (`If-None-Match`) | request | str hoặc rỗng | không có; trùng ETag đã lưu; khác |
| khóa cache, ETag đã lưu, phản hồi đã cache | cache | — | có; không |
| phản hồi của `handler` | tham số | `HttpResponse` | nên cache / không nên cache |
| `headers` | tham số | dict | header thêm vào phản hồi |

**Output**: `HttpResponse` (đã gắn header cache theo `timeout` và `headers`)

| Điều kiện | Kết quả |
|---|---|
| ETag yêu cầu trùng ETag đã lưu | 304 Not Modified |
| Có phản hồi đã cache | Phản hồi đã cache |
| Phản hồi mới không nên cache | Phản hồi mới, không có ETag |
| Chưa có ETag (hoặc ETag yêu cầu khác ETag đã lưu) | Tính ETag từ phản hồi mới và lưu vào cache |
| ETag yêu cầu trùng ETag vừa tính | 304 Not Modified |
| Còn lại | Phản hồi mới có header `ETag: "<etag>"` |

---

<a id="u035"></a>

### U035 `orga_events`
`orga/context_processors.py:23-82` · hàm (context processor) · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| đường dẫn | request | str | bắt đầu `/orga/`; khác |
| người dùng | request | `User` | không có / ẩn danh; đã đăng nhập |
| `request.event` | request | `Event` hoặc rỗng | không có; có (có / không có tên miền riêng; công khai / không) |
| quyền | DB | — | xem sự kiện; xem lịch phía ban tổ chức |
| phiên con trong phiên | request | str | chưa có; có nhưng không còn tồn tại; còn |
| phản hồi các tín hiệu điều hướng, `html_head` | plugin | — | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Không phải `/orga/` | `{}` |
| Chưa đăng nhập | `{"settings"}` |
| Không có sự kiện | `settings` + `nav_global` (mục điều hướng toàn cục khác rỗng) |
| Có sự kiện | `settings`, `nav_event` (gộp các list phản hồi), `nav_settings`, `nav_settings_expanded` (đường dẫn trùng một mục cài đặt), `html_head`, `pagination_sizes` = `[50, 100, 250]` |
| Có tên miền riêng và (sự kiện chưa công khai mà có quyền xem, hoặc có quyền xem lịch) | `new_session` = khóa phiên con cho tên miền riêng; tạo mới (liên kết với phiên hiện tại) nếu chưa có hoặc không còn tồn tại |

---

<a id="u036"></a>

### U036 `ReviewTable._load_all_scores`
`orga/tables/submission.py:770-817` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài trong bảng | self | list | rỗng; có |
| hạng mục độc lập | self | list | — |
| review và điểm | DB | — | điểm thuộc / không thuộc hạng mục độc lập |
| `self.can_see_all_reviews` | self | bool | True; False |
| `self.aggregate_method` | self | str | `median`; khác |
| `self.request_user` | self | `User` | — |

**Output** (`self._scores_cache`: id bài → (id hạng mục → điểm))

| Điều kiện | Kết quả |
|---|---|
| Không có bài | `{}` |
| Xem mọi review | Với mỗi bài và hạng mục độc lập: trung vị (`median`) hoặc trung bình (khác) của mọi điểm, làm tròn 1 chữ số |
| Không xem mọi review | Chỉ điểm hạng mục độc lập trong review của chính người xem |

---

<a id="u037"></a>

### U037 `SpeakerMergeForm.__init__`
`person/interfaces/forms/profile.py:250-316` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `merged`, `survivor` | tham số | `SpeakerProfile` | — |
| giá trị các trường hồ sơ | DB | — | rỗng / có ở mỗi bên; `locale` có / không có tên hiển thị |
| ảnh đại diện | DB | — | có ở ít nhất một bên; không bên nào |
| lịch rảnh | DB | list | có ở ít nhất một bên; không bên nào |
| câu hỏi diễn giả đang hoạt động và câu trả lời | DB | — | có ở ít nhất một bên; không bên nào |

**Output**: `self.items` (danh sách mục so sánh)

| Điều kiện | Kết quả |
|---|---|
| Mỗi trường hồ sơ gộp được | Một mục (luôn có); giá trị rỗng thành `""`; ngôn ngữ hiện bằng tên; tiểu sử kiểu `markdown`, còn lại `text` |
| Có ảnh ở ít nhất một bên | Mục `picture` |
| Có lịch rảnh ở ít nhất một bên | Mục `availability` |
| Mỗi câu hỏi có câu trả lời ở ít nhất một bên | Mục `question_<id>` (bên thiếu là `""`) |
| Câu hỏi không có câu trả lời ở cả hai | Không có mục |

---

<a id="u038"></a>

### U038 `Submission.editable`
`submission/models/submission.py:352-393` · thuộc tính (cached) · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| sự kiện của bài | DB | — | chưa gắn (bài chưa lưu); có |
| hạn chót (loại bài, không thì CfP) | DB | datetime hoặc `None` | `None`; chưa qua; đã qua |
| trạng thái | DB | str | `DRAFT`; `SUBMITTED`; nhóm được chấp nhận; khác |
| mã truy cập | DB | — | không có; còn hiệu lực thời gian; hết hiệu lực |
| track / loại bài yêu cầu mã | DB | bool | — |
| tính năng `speakers_can_edit_submissions` | DB | bool | — |
| giai đoạn review đang hoạt động | DB | — | không có; cho / không cho diễn giả sửa |

**Output**: bool (hoặc giá trị falsy)

| Điều kiện | Kết quả |
|---|---|
| Bài chưa có sự kiện | `True` |
| Nháp, track hoặc loại bài yêu cầu mã mà không có mã còn hiệu lực | `False` |
| Nháp, còn lại | Đúng khi còn hạn hoặc có mã còn hiệu lực |
| Không phải nháp, tính năng tắt | `False` |
| `SUBMITTED` | Đúng khi còn hạn hoặc giai đoạn review cho diễn giả sửa (ngược lại falsy, có thể là `None`) |
| Khác | Đúng khi thuộc nhóm được chấp nhận |

---

<a id="u039"></a>

### U039 `talk_card`
`agenda/views/ascii.py:41-108` · hàm (generator) · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `talk` | tham số | `TalkSlot` | có `submission`; không có `submission` (slot khác như giải lao) |
| `talk.duration` | DB | int (phút) | quyết định chiều cao thẻ `h = duration // 5 - 1`. Các ngưỡng của `h`: ≤ 4 / > 4; ≤ 5 / > 5 |
| tiêu đề | DB | str | lấy `submission.title`, hoặc `description` nếu không có bài. Ngắn (vừa số dòng tối đa); dài hơn số dòng tối đa |
| tên diễn giả | DB | str | rỗng; ngắn; dài hơn độ rộng |
| `submission.content_locale` | DB | str | mã ngôn ngữ |
| `col_width` | tham số | int | độ rộng cột; vùng chữ = `col_width - 4` |

**Output**

Kết quả là dãy chuỗi, mỗi chuỗi dài `col_width` ký tự (không tính mã màu ANSI). Tổng số dòng là `h + 1` khi nội dung không vượt quá chiều cao.

| Điều kiện | Kết quả |
|---|---|
| `h > 4` | Dòng đầu là dòng trống |
| Luôn luôn | Các dòng tiêu đề, in đậm, ngắt theo vùng chữ. Số dòng tiêu đề tối đa là 1 nếu `h ≤ 5`, ngược lại là `h - 4` |
| Tiêu đề dài hơn số dòng tối đa | Dòng tiêu đề cuối chứa phần còn lại, bị cắt và kết thúc bằng `…` |
| Còn hơn 2 dòng sau tiêu đề | Thêm một dòng trống |
| Có bài, có tên diễn giả, còn ≤ 3 dòng sau tiêu đề | Một dòng chứa tên diễn giả (màu vàng) và mã ngôn ngữ ở cuối dòng. Tên dài hơn `vùng chữ - 4` bị cắt kèm `…` |
| Có bài, có tên diễn giả, còn > 3 dòng sau tiêu đề | Dòng tên diễn giả (cắt kèm `…` nếu dài hơn vùng chữ); thêm dòng trống nếu còn > 4 dòng; rồi dòng mã ngôn ngữ căn phải |
| Có bài, tên diễn giả rỗng | Chỉ dòng mã ngôn ngữ căn phải |
| Không có bài | Không có dòng diễn giả và dòng ngôn ngữ |
| Luôn luôn | Lấp dòng trống cho đủ chiều cao |

**Tùy chọn**
- Mục đích: dựng thẻ ASCII cho một bài trong lịch dạng văn bản.
- Ký tự điều khiển trong tiêu đề và tên được loại bỏ trước khi hiển thị.

---

<a id="u040"></a>

### U040 `SubmitWizard.done`
`cfp/views/wizard.py:114-161` · phương thức · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `draft` | tham số | bool, mặc định False | True; False |
| `steps` | tham số | list bước hoặc `None` | `None` (dùng mọi bước của flow); danh sách cụ thể |
| mã bài trong session | session | str hoặc rỗng | không có; trỏ tới bài đã nộp (không phải nháp) của người dùng; trường hợp khác |
| `request.user` | request | `User` | đã đăng nhập; vô danh |
| trạng thái hoàn thành của từng bước | session | bool | mọi bước áp dụng được đã hoàn thành; có bước chưa |
| khóa chống nộp đồng thời | cache | — | chưa có; đã có (đang có lượt nộp khác) |
| giới hạn số bài | DB | — | chưa đạt; đã đạt |
| lỗi khi lưu | — | — | không lỗi; có ngoại lệ |

**Output** (xét theo thứ tự)

| Điều kiện | Kết quả |
|---|---|
| Session có mã của bài người dùng đã nộp | Chuyển về danh sách bài, không lưu gì (tránh nộp trùng) |
| Có bước áp dụng được chưa hoàn thành | Chuyển tới bước đó, kèm `?draft=1` nếu đang lưu nháp |
| Không phải nháp và khóa nộp đang bị giữ | Chuyển về danh sách bài, không lưu gì |
| Không phải nháp và người dùng đã đạt giới hạn số bài | Thông báo lỗi giới hạn; bài được lưu ở dạng nháp |
| Có ngoại lệ khi lưu | Giải phóng khóa và ném lại ngoại lệ |
| Còn lại | Lưu dữ liệu của bước `user` trước, rồi của các bước còn lại; ghi mã bài vào session; chuyển về danh sách bài |

**Tùy chọn**
- Khóa chống nộp đồng thời có thời hạn 60 giây và chỉ đặt khi không phải nháp.

---

<a id="u041"></a>

### U041 `ProfilePictureField.clean`
`common/forms/fields.py:291-350` · phương thức · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | dict `{action, file}` hoặc khác | không phải dict; dict |
| `action` | tham số | str, mặc định `"keep"` | `keep`; `remove`; `select_<pk>`; `upload`; giá trị khác |
| `file` | tham số | file tải lên hoặc rỗng | rỗng; có |
| phần mở rộng, kiểu MIME của file | tham số | str | là ảnh JPG/PNG/GIF/WebP; không phải |
| kích thước file | tham số | int (byte) | ≤ 10 MB; > 10 MB |
| `self.required` | self | bool | True; False |
| `self.current_picture` | self | ảnh hiện tại hoặc rỗng | có; không |
| `self.upload_only` | self | bool | True; False |
| ảnh theo `<pk>` | DB | `ProfilePicture` | thuộc người dùng; không tồn tại hoặc của người khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` không phải dict | `None` |
| `keep`, bắt buộc và chưa có ảnh | `ValidationError` "Please provide a profile picture!" (`required`) |
| `keep`, trường hợp khác | `None` (giữ nguyên ảnh) |
| `remove`, bắt buộc | `ValidationError` "Please provide a profile picture!" |
| `remove`, không bắt buộc | `False` (xóa ảnh) |
| `select_<pk>` khi chỉ cho tải lên, hoặc `<pk>` không phải số, hoặc ảnh không thuộc người dùng | `ValidationError` "Invalid picture selection." |
| `select_<pk>` hợp lệ | Đối tượng ảnh đã chọn |
| `upload` không có file | `ValidationError` "No file was uploaded." |
| `upload`, phần mở rộng hoặc kiểu MIME không phải ảnh được phép | `ValidationError` "Please upload an image file (JPG, PNG, GIF, or WebP)." |
| `upload`, file lớn hơn 10 MB | `ValidationError` "Please do not upload files larger than 10 MB!" |
| `upload`, nội dung không phải ảnh hợp lệ | `ValidationError` |
| `upload` hợp lệ | Chính file đó |
| `action` khác các giá trị trên | `None` |

**Tùy chọn**
- Biên kích thước: đúng 10 MB hợp lệ; 10 MB + 1 byte lỗi.

---

<a id="u042"></a>

### U042 `CfPEditorMixin._build_field_data`
`orga/views/cfp.py:975-1026` · phương thức · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `key` | tham số | str | — |
| cài đặt trường trong CfP | DB | dict | có; không (dùng mặc định); `visibility` `do_not_ask` / `optional` / `required` |
| `auto_required` | tham số | tập | chứa / không chứa `key` |
| lý do tự ẩn | self | str hoặc rỗng | — |
| `fields_config` | tham số | list | có nhãn / gợi ý tùy chỉnh (chuỗi hoặc dict ngôn ngữ); không |
| `form` | tham số | form hoặc `None` | có / không có trường `key` |

**Output**: dict dữ liệu trường hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| Không bắt buộc tự động, `do_not_ask`, không có lý do tự ẩn | `None` |
| Bắt buộc tự động | `required` = True |
| `do_not_ask` (có lý do tự ẩn) | `required` = `None` |
| Còn lại | `required` = (`visibility` == `required`) |
| Có nhãn tùy chỉnh | `label` = nhãn tùy chỉnh; trường form (nếu có) nhận nhãn đó |
| Không | `label` = U248 |
| Có gợi ý tùy chỉnh và có trường form | Trường form nhận gợi ý đã render |
| Luôn luôn | Dict có `key`, `help_text`, `min_length`, `max_length`, `max`, `is_question` = False, `form_field`, `default_value`, `auto_hidden_reason`, `is_auto_required` |

---

<a id="u043"></a>

### U043 `FrabJsonExporter._get_data`
`schedule/interfaces/exporters.py:199-313` · phương thức · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| sự kiện, lịch, metadata | self | — | — |
| phòng xuất | self | list | mô tả rỗng; có |
| dữ liệu theo ngày | self (U014) | list | — |
| mỗi bài | DB | `Submission` | có / không có ảnh; có / không có track |
| mỗi diễn giả | DB | — | có / không có ảnh; CfP có / không yêu cầu ảnh |
| tài nguyên công khai | DB | list | có link; tệp |

**Output**: dict định dạng Frab

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `url`, `version`, `base_url`, `conference` (mã, tên, ngày đầu / cuối, số ngày, khung "00:05", múi giờ, màu, `rooms`, `tracks`, `days`) |
| Phòng | `{name, slug, guid, description (rỗng → None), capacity}` |
| Ngày | `{index, date, day_start, day_end, rooms: {tên phòng: [bài]}}` |
| Bài | `{guid, code, id, logo, date, start, end, duration, room, slug, url, title, subtitle: "", track, type, language, abstract, description, recording_license: "", do_not_record, persons, links, feedback_url, origin_url, attachments}` |
| — Không có ảnh / track | `logo` / `track` = `None` |
| Diễn giả | `{code, name, avatar, biography, public_name, guid, url}`; `avatar` chỉ có khi diễn giả có ảnh và CfP yêu cầu ảnh, còn lại `None` |
| Tài nguyên có link | Vào `links` |
| Tài nguyên là tệp | Vào `attachments` |

---

<a id="u044"></a>

### U044 `ProfilePictureWidget.get_context`
`common/forms/widgets.py:747-786` · phương thức · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name`, `attrs` | tham số | str, dict | `attrs` có / không có `id` |
| `value` | tham số | dict `{action}` hoặc khác | không phải dict; `action` rỗng / `keep` / `upload`; `remove`; `select_<pk>` (pk có / không có trong danh sách ảnh) |
| `self.stored_filename` | self | str hoặc rỗng | có file tạm đã tải lên; không |
| `self.is_required` | self | bool | True; False |
| danh sách ảnh | self | kết quả U071 | — |

**Output** (các khóa trong `context["widget"]`)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `widget_id` = `attrs["id"]` nếu có, ngược lại `name` |
| `action` rỗng / `keep` / `upload` | `action` = `"upload"` nếu có file tạm, ngược lại `"keep"` |
| `action` = `remove` | `current_picture` = `None` |
| `action` = `select_<pk>` và có ảnh khớp | `current_picture` = ảnh đó (`pk`, `url`, `thumbnail_url`); trong `other_pictures` chỉ ảnh đó có `is_current` = True |
| `action` = `select_<pk>` và không có ảnh khớp | Giữ nguyên danh sách ảnh |
| `action` = `upload` | `stored_filename` = tên file tạm; các trường hợp khác là `None` |
| Trường không bắt buộc và (có ảnh hiện tại hoặc có file tạm) | `can_remove` = True; ngược lại False |
| Luôn luôn | Có thêm `current_picture`, `other_pictures` |

---

<a id="u045"></a>

### U045 `activitylog_object_parts`
`common/log.py:504-560` · hàm · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `activitylog.content_object` | DB | đối tượng | `Submission`; `SubmissionComment`; `Review`; `Question`; `AnswerOption`; `Answer` (có / không gắn bài); `CfP`; `MailTemplate`; `QueuedMail`; `SpeakerProfile`; `Event`; loại khác (có / không có URL chung) |

**Output**: bộ ba `(text, url, link_text)`; chuỗi do người dùng nhập đều được escape HTML

| Điều kiện | Kết quả |
|---|---|
| `Submission` | Nhãn loại bài; URL trang bài phía ban tổ chức; tiêu đề bài |
| `SubmissionComment` | Nhãn loại bài; URL trang bình luận + `#comment-<pk>`; tiêu đề bài |
| `Review` | Nhãn loại bài; URL trang review của bài; tiêu đề bài |
| `Question` | "Custom field"; URL câu hỏi; nội dung câu hỏi |
| `AnswerOption` | "Custom field"; URL câu hỏi chứa lựa chọn; nội dung câu hỏi |
| `Answer` | "Response to custom field"; URL bài nếu có bài, ngược lại URL câu hỏi; nội dung câu hỏi |
| `CfP` | `""`; URL trang văn bản CfP; "Call for Proposals" |
| `MailTemplate` | "Email template"; URL mẫu thư; tiêu đề thư |
| `QueuedMail` | "Email"; URL thư; tiêu đề thư |
| `SpeakerProfile` | "Speaker"; URL hồ sơ phía ban tổ chức; tên hiển thị |
| `Event` | "Event"; URL trang quản trị sự kiện; tên sự kiện |
| Loại khác có URL chung | `""`; URL đó; chuỗi biểu diễn của đối tượng |
| Loại khác không có URL | `("", "", "")` |
| `link_text` rỗng | `link_text` = `url` |

---

<a id="u046"></a>

### U046 `Command.handle` (lệnh `shell`)
`common/management/commands/shell.py:59-141` · phương thức · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| chế độ không tương tác | tham số dòng lệnh | bool | có (`-c` hoặc stdin không phải terminal); không |
| `print_sql` | tham số dòng lệnh | bool | bật; tắt |
| `unsafe_disable_scopes` | tham số dòng lệnh | bool | bật; tắt |
| `event` | tham số dòng lệnh | str | không có; slug có thật (không phân biệt hoa thường); slug không có |
| `no_startup` | tham số dòng lệnh | bool | bật; tắt |
| biến `PYTHONSTARTUP` | môi trường | str | đã có; chưa có |
| `interface` | tham số dòng lệnh | str | `bpython`; `python`; khác (dùng IPython nếu cài) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tương tác | Mức chi tiết đặt về 0 |
| `print_sql` bật | Mọi câu SQL được in ra |
| `unsafe_disable_scopes` bật | Mở shell không giới hạn phạm vi sự kiện |
| Không có `event` | In lỗi "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"; thoát -1 |
| Slug không tồn tại | In lỗi "Event not found!"; thoát -1 |
| `no_startup`, hoặc đã có `PYTHONSTARTUP`, hoặc không tương tác | Mở shell trong phạm vi sự kiện, không tạo file khởi động |
| Còn lại | Tạo file khởi động tạm gán biến `event`; in `event` và giá trị theo kiểu IPython hoặc Python; mở shell trong phạm vi sự kiện |
| Sau khi shell kết thúc (kể cả lỗi) | Xóa biến `PYTHONSTARTUP` và file khởi động tạm |

---

<a id="u047"></a>

### U047 `ActionsColumn.render`
`common/tables/columns.py:376-418` · phương thức · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.actions` | self | list | rỗng; có |
| `record.pk` | tham số | int hoặc rỗng | rỗng; có |
| người dùng | `table.user` hoặc request | `User` hoặc rỗng | quyết định thao tác nào hiển thị |
| mỗi thao tác hiển thị | self | dict | `destructive`; `as_button` (mặc định True); `in_menu` (mặc định True); có / không `label`, `title` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có thao tác hoặc bản ghi không có `pk` | `""` |
| Thao tác `destructive` | Vào nhóm mục nguy hiểm của menu (văn bản = nhãn hoặc tiêu đề); không thành nút |
| Thao tác `as_button` | Thêm nút (U154) |
| Thao tác `in_menu` có tiêu đề hoặc nhãn | Thêm mục menu |
| Có mục menu hoặc mục nguy hiểm | Thêm menu thả xuống (biểu tượng `…`); có `<hr>` ngăn khi có cả hai nhóm |
| Luôn luôn (khi qua dòng đầu) | HTML an toàn `<div class="action-column">` chứa các nút rồi menu; rỗng bên trong nếu không có thao tác hiển thị |

---

<a id="u048"></a>

### U048 `build_changelog`
`schedule/domain/changelog.py:11-62` · hàm · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `limit` | tham số | int hoặc `None` | `None` / 0; ≥ 1 (nhỏ hơn / bằng / lớn hơn số lịch) |
| lịch đã phát hành | DB | list | rỗng; có |

**Output**: list lịch (mới nhất trước)

| Điều kiện | Kết quả |
|---|---|
| Không có lịch phát hành | `[]` |
| Có `limit` | Tối đa `limit` lịch |
| Không | Tất cả lịch |
| — Mỗi lịch | Có lịch trước đó (lịch kế tiếp trong danh sách, kể cả lịch thứ `limit + 1`; lịch cuối cùng thì `None`) và danh sách slot hiển thị có phòng, giờ, bài (kèm phòng, bài) |

---

<a id="u049"></a>

### U049 `set_submission_state`
`submission/domain/submission.py:190-265` · hàm · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | trạng thái hiện tại |
| `new_state` | tham số | str | bằng trạng thái hiện tại; `SUBMITTED` từ nháp / chưa có; `REJECTED` / `CANCELED` / `WITHDRAWN`; `ACCEPTED` (từ `CONFIRMED` / từ trạng thái khác); khác |
| `person`, `orga`, `from_pending` | tham số | — | — |
| plugin | tín hiệu | — | từ chối; không |

**Output**: `None`

| Điều kiện | Kết quả |
|---|---|
| Trạng thái không đổi | Chỉ xóa trạng thái chờ |
| Không phải lần nộp đầu, plugin từ chối | `SubmissionError` |
| Còn lại | Đặt trạng thái mới, xóa trạng thái chờ, lưu; đồng bộ slot; gửi tín hiệu đổi trạng thái (cũ = `None` nếu là nháp) |
| — Sang `REJECTED` / `CANCELED` / `WITHDRAWN` | Bỏ đánh dấu nổi bật |
| — Trạng thái cũ hoặc mới thuộc nhóm được chấp nhận | Làm mới thay đổi lịch chưa phát hành (khi commit) |
| — Không phải lần nộp đầu | Ghi nhật ký theo trạng thái mới, kèm trạng thái cũ và `from_pending` |
| — Sang `REJECTED`, hoặc `ACCEPTED` không từ `CONFIRMED` | Gửi thư quyết định |

---

<a id="u050"></a>

### U050 `TalkSlotViewSet.get_queryset`
`api/views/schedule.py:312-379` · phương thức · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không |
| `self.is_orga` | self | bool | người dùng là ban tổ chức; không |
| `self.action` | self | str | `"list"`; hành động khác |
| tham số `expand` | request | danh sách trường | rỗng; có `submission` hoặc `submission.*`; có `submission.track` / `submission.submission_type` |
| tham số lọc | request | — | có ít nhất một tham số lọc; không có |
| lịch hiện tại | DB | `Schedule` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | Queryset mặc định của view |
| Ban tổ chức | Tập gốc là mọi slot của mọi lịch thuộc sự kiện |
| Không phải ban tổ chức | Tập gốc là các slot công khai |
| Hành động `list`, không có tham số lọc nào | Chỉ giữ slot thuộc lịch hiện tại (không có lịch hiện tại thì rỗng) |
| Hành động `list` có tham số lọc, hoặc hành động khác | Giữ nguyên tập gốc |
| Có `expand` | Nạp kèm bài, diễn giả, tag, tài nguyên, track, loại bài; tập bản ghi không đổi |

---

<a id="u051"></a>

### U051 `get_font_css`
`common/fonts.py:63-101` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `display_settings["heading_font"]` | cấu hình | str | rỗng; tên font có sẵn; tên không có |
| `display_settings["text_font"]` | cấu hình | str | rỗng; tên font có sẵn; tên không có |
| font có sẵn của sự kiện | cấu hình / môi trường | dict | rỗng; có font |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cả hai font đều rỗng | `""` |
| Sự kiện không có font nào | `""` |
| Không font nào được chọn có trong danh sách font | `""` |
| Còn lại | Các khối `@font-face` của font được chọn (U103, nếu có), rồi khối `:root { … }` |
| Font tiêu đề hợp lệ | `:root` có `--font-family-title: "<font>", var(--font-fallback);` |
| Font văn bản hợp lệ | `:root` có `--font-family: "<font>", var(--font-fallback);` |

---

<a id="u052"></a>

### U052 `process_image`
`common/image.py:124-184` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `image` | tham số | file ảnh của model | đọc lỗi; đọc được nhưng rỗng hoặc định dạng không cho phép; ảnh hợp lệ |
| kiểu trường | DB | `ImageField` hoặc trường file khác | — |
| các trường ảnh thu nhỏ trên model | DB | — | có / không có trường; trường có / không có file |
| hướng xoay EXIF | tham số | int | 5–8 (ảnh xoay 90°); giá trị khác |
| kích thước tối đa | môi trường | `IMAGE_DEFAULT_MAX_WIDTH`, `_HEIGHT` | — |
| đuôi file gốc | tham số | str | `.webp`; đuôi khác |
| `generate_thumbnail` | tham số | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đọc ảnh lỗi | Ghi log lỗi, giữ nguyên file |
| Ảnh rỗng / định dạng không cho phép, trường không phải `ImageField` | Không làm gì |
| Ảnh rỗng / định dạng không cho phép, trường là `ImageField` | Xóa file ảnh và các ảnh thu nhỏ đang có, cập nhật bản ghi; lỗi khi xóa chỉ ghi log |
| Ảnh hợp lệ | Thu nhỏ để vừa kích thước tối đa (đảo chiều rộng / cao nếu ảnh xoay 90°), xoay theo EXIF, bỏ metadata, lưu thành `.webp` (U326) |
| Lưu WebP thất bại vì file đã bị thay | Dừng, không xóa file gốc, không tạo ảnh thu nhỏ |
| Lưu thành công và đuôi gốc không phải `.webp` | Xóa file gốc (lỗi bị bỏ qua) |
| Lưu thành công và `generate_thumbnail` = True | Tạo ảnh thu nhỏ cho mọi kích thước |

---

<a id="u053"></a>

### U053 `EventDashboardView.get_attention_items`
`orga/views/dashboard.py:205-297` · phương thức · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `can_change_settings` | tham số | bool | True; False |
| sự kiện công khai | DB | bool | — |
| CfP đang mở, rào cản mã truy cập | DB | — | không; mọi track cần mã (`track`); mọi loại bài cần mã |
| `self.reviews_missing` | self | int | 0; > 0 |
| `counts["pending"]`, `counts["accepted"]` | tham số | int | 0; > 0 |
| quyền xem hộp thư đi, số thư chờ | DB | — | không quyền; 0; > 0 |

**Output**: list mục cần chú ý (theo thứ tự)

| Điều kiện | Kết quả |
|---|---|
| Có quyền cài đặt và sự kiện chưa công khai | Mục `{"type": "live"}` |
| Có quyền, CfP mở, mọi track cần mã | Cảnh báo "Your CfP is open, but every track requires an access code, …", liên kết tới trang track |
| Có quyền, CfP mở, rào cản khác | Cảnh báo "Your CfP is open, but nobody can submit a proposal without an access code.", liên kết tới loại bài |
| Có bài chờ review | Mục đếm, liên kết "Review now" |
| Có bài thay đổi đang chờ | Mục đếm, liên kết danh sách bài lọc theo trạng thái chờ (trừ nháp) |
| Có bài chấp nhận chưa xác nhận | Mục đếm, liên kết danh sách bài `accepted` |
| Có quyền và có thư chờ | Mục đếm, liên kết hộp thư đi |

---

<a id="u054"></a>

### U054 `UserSettings.post`
`orga/views/person.py:80-128` · phương thức · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | request (POST) | str | `cancel_email_change`; khác |
| form đăng nhập / hồ sơ / token | request | — | được gửi và hợp lệ; được gửi nhưng không hợp lệ; không gửi |
| người dùng là ban tổ chức | DB | bool | — |
| `tokenupgrade`, `revoke` | request (POST) | id token | không có; token của người dùng; id lạ |

**Output** (xét lần lượt, nhánh đầu tiên khớp được thực hiện)

| Điều kiện | Kết quả |
|---|---|
| `cancel_email_change` | Hủy yêu cầu đổi email; thông báo đã hủy; chuyển hướng |
| Form đăng nhập hợp lệ | Lưu; "saved"; nếu đổi email thì báo đã gửi email xác nhận; chuyển hướng |
| Form hồ sơ hợp lệ | Lưu; "saved"; ghi nhật ký `pretalx.user.profile.update`; chuyển hướng |
| Form token hợp lệ và là ban tổ chức | Tạo token; hiển thị token một lần; ghi nhật ký `pretalx.user.token.create`; chuyển hướng |
| `tokenupgrade` có giá trị | Nếu là token của người dùng: nâng cấp, "The API token has been upgraded."; luôn chuyển hướng |
| `revoke` có giá trị | Nếu là token của người dùng: thu hồi, "The API token was revoked."; luôn chuyển hướng |
| Không nhánh nào khớp | Thông báo lỗi lưu; hiển thị lại trang |

---

<a id="u055"></a>

### U055 `ReviewDashboard.post`
`orga/views/review.py:142-212` · phương thức · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các khóa POST | request | dict | `s-<mã>` = `accept` / `reject`; khóa / giá trị khác |
| bài theo mã | DB | — | ở trạng thái `SUBMITTED`; không tìm thấy / trạng thái khác |
| quyền trên bài | DB | bool | có; không |
| chế độ chờ (`pending`) | request | bool | True; False |
| diễn giả của bài | DB | — | có / không có tài khoản |

**Output**: trang bảng review, kèm thông báo

| Điều kiện | Kết quả |
|---|---|
| Khóa / giá trị không hợp lệ | Bỏ qua |
| Bài không tìm thấy hoặc không có quyền | Đếm lỗi |
| Chế độ chờ | Đặt trạng thái chờ (chấp nhận / từ chối) cho bài |
| Không chế độ chờ | Đổi trạng thái bài ngay (do ban tổ chức) |
| — Có diễn giả không có tài khoản | Cảnh báo "The following speakers have no account and were not emailed automatically: <tên>" |
| Có ≥ 1 bài đổi | "Success! <a> proposals were accepted, <r> proposals were rejected." (+ "We were unable to change the state of <e> proposals." nếu có lỗi) |
| Không bài nào đổi | Lỗi "We were unable to change the state of all <e> proposals." |

---

<a id="u056"></a>

### U056 `calculate_schedule_changes`
`schedule/domain/changes.py:166-243` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | `Schedule` | có / không có lịch trước |
| slot (bài, phòng, giờ) lịch cũ / mới | DB | — | giống nhau; chỉ ở lịch cũ; chỉ ở lịch mới |
| bài | DB | — | chỉ ở lịch cũ; chỉ ở lịch mới; ở cả hai |

**Output**: dict `{count, action, new_talks, canceled_talks, moved_talks}`

| Điều kiện | Kết quả |
|---|---|
| Không có lịch trước | `action = "create"`, các danh sách rỗng, `count = 0` |
| Còn lại | `action = "update"` |
| — Bài chỉ ở lịch cũ | Các slot của bài vào `canceled_talks` |
| — Bài chỉ ở lịch mới | Các slot của bài vào `new_talks` |
| — Bài ở cả hai, có slot khác nhau | Phân loại theo U057 |
| — Slot giống hệt | Không thay đổi |
| — `count` | Tổng độ dài ba danh sách |

---

<a id="u057"></a>

### U057 `_handle_submission_move`
`schedule/domain/changes.py:246-286` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | — |
| `old_slots`, `new_slots` | tham số | dict slot | số slot của bài (sau khi bỏ các slot trùng phòng + giờ): cũ > mới; cũ = mới; cũ < mới |

**Output**: `(new, canceled, moved)`

| Điều kiện | Kết quả |
|---|---|
| Slot trùng (phòng, giờ) ở hai bên | Không xuất hiện ở đâu |
| Cũ nhiều hơn mới | Phần dư (đầu danh sách cũ) vào `canceled` |
| Mới nhiều hơn cũ | Phần dư (đầu danh sách mới) vào `new` |
| Các cặp còn lại | Vào `moved`: `{submission, old_start, new_start, old_room, new_room, new_info (thông tin diễn giả của phòng mới), new_slot}` |

---

<a id="u058"></a>

### U058 `apply_uploaded_options`
`submission/domain/question.py:42-90` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question` | tham số | `Question` | sự kiện một / nhiều ngôn ngữ |
| `options` | tham số | list (str hoặc i18n) | rỗng; có |
| `replace` | tham số | bool | True; False |
| lựa chọn hiện có | DB | — | trùng / không trùng; cùng / khác vị trí |

**Output**: `None`

| Điều kiện | Kết quả |
|---|---|
| `options` rỗng | Không làm gì |
| `replace` | Xóa mọi câu trả lời và lựa chọn của câu hỏi; tạo lại theo thứ tự, vị trí từ 1 |
| Còn lại | So khớp theo chuỗi (i18n nếu lựa chọn đầu là i18n và sự kiện nhiều ngôn ngữ, không thì theo ngôn ngữ mặc định) |
| — Lựa chọn mới | Tạo với vị trí theo thứ tự và mã định danh duy nhất |
| — Đã có, khác vị trí | Cập nhật vị trí |
| — Đã có, cùng vị trí | Không đổi |
| — Lựa chọn hiện có không nằm trong danh sách | Giữ nguyên |

---

<a id="u059"></a>

### U059 `draw_dt_line`
`agenda/views/ascii.py:127-182` · hàm · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `dt` | tham số | datetime | mốc thời gian của dòng |
| `is_tick` | tham số | bool | True (mốc :00 hoặc :30); False |
| `starting_events`, `running_events`, `ending_events` | tham số | dict phòng → slot hoặc `None` | mỗi phòng: có / không có bài bắt đầu, đang chạy, kết thúc tại `dt` |
| `rooms` | tham số | list tên phòng | 1 phòng; ≥ 2 phòng |
| `col_width` | tham số | int | độ rộng cột |
| `cards_by_id` | tham số | dict id slot → iterator dòng thẻ | phải còn dòng cho mỗi bài đang chạy |

**Output**

Kết quả là một chuỗi, gồm phần nhãn rồi lần lượt phần của từng phòng.

| Điều kiện | Kết quả |
|---|---|
| `is_tick` = True | Mở đầu bằng `"HH:MM --"`, ký tự lấp là `-` |
| `is_tick` = False | Mở đầu bằng 8 khoảng trắng, ký tự lấp là khoảng trắng |
| Phòng đầu có bài bắt đầu hoặc kết thúc | Ký tự giao nhau + `─` × `col_width` |
| Phòng đầu có bài đang chạy | `│` + dòng tiếp theo của thẻ bài đó |
| Phòng đầu trống | Ký tự lấp × (`col_width` + 1) |
| Mỗi cặp phòng liền kề | Ký tự nối (theo U101), rồi: dòng tiếp theo của thẻ nếu phòng phải có bài đang chạy; `─` × `col_width` nếu phòng phải có bài bắt đầu/kết thúc; ký tự lấp × `col_width` nếu trống |
| Phòng cuối có bài bắt đầu hoặc kết thúc / đang chạy / trống | Kết thúc bằng ký tự giao nhau / `│` / ký tự lấp |
| Iterator thẻ của bài đang chạy đã hết dòng | Ngoại lệ `StopIteration` |

---

<a id="u060"></a>

### U060 `AnswerViewSet.perform_create`
`api/views/question.py:284-323` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question` | tham số (`validated_data`) | `Question` | kiểu chọn một; chọn nhiều; file; kiểu khác |
| `submission`, `speaker`, `review` | tham số | đối tượng hoặc `None` | đối tượng đích là cái đầu tiên có giá trị theo thứ tự này |
| `options` | tham số | list | rỗng; ≥ 1 phần tử |
| `answer_file`, `answer` | tham số | file / str | có; không |
| câu trả lời hiện có | DB | `Answer` hoặc `None` | chưa có; có, cùng giá trị; có, khác giá trị |
| `request.user` | request | `User` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi chọn một | Giá trị lưu là lựa chọn đầu tiên, hoặc rỗng nếu không có |
| Câu hỏi chọn nhiều | Giá trị lưu là toàn bộ danh sách lựa chọn |
| Câu hỏi kiểu file | Giá trị lưu là `answer_file`, nếu không có thì `answer` |
| Kiểu khác | Giá trị lưu là `answer` |
| Luôn luôn | Câu trả lời được tạo mới hoặc cập nhật trong DB, và được gán vào `serializer.instance` |
| Chưa có câu trả lời cũ | Ghi nhật ký `.update` (người thực hiện, `orga=True`) với dữ liệu mới `{"question-<pk>": giá trị mới}`, không có dữ liệu cũ |
| Có câu trả lời cũ và giá trị thay đổi | Ghi nhật ký `.update` có cả dữ liệu cũ và mới |
| Có câu trả lời cũ và giá trị không đổi | Không ghi nhật ký |

**Tùy chọn**
- Toàn bộ thao tác chạy trong một transaction.

---

<a id="u061"></a>

### U061 `RequestRequire.__init__`
`cfp/forms.py:103-158` · phương thức (khởi tạo) · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `Meta.request_require` | self | danh sách tên trường | — |
| `visibility` của mỗi trường | cấu hình CfP (mặc định theo `default_fields`) | str | `"do_not_ask"`; `"optional"`; `"required"` |
| `min_length`, `max_length` của mỗi trường | cấu hình CfP | int hoặc rỗng | cả hai rỗng; chỉ min; chỉ max; cả hai |
| `count_length_in` | cấu hình CfP | str | `"chars"`; `"words"` |
| `tag_limits` | cấu hình CfP | cặp (min, max) | cả hai rỗng; có ít nhất một giới hạn |
| help text sẵn có của trường `tags` | self | str | rỗng; có |

**Output** (thay đổi tập trường của form)

| Điều kiện | Kết quả |
|---|---|
| `visibility` = `"do_not_ask"` | Trường bị xóa khỏi form |
| Trường không có trong form | Bỏ qua |
| `visibility` = `"required"` / `"optional"` | Trường bắt buộc / không bắt buộc |
| Có `min_length` hoặc `max_length` | Widget có thuộc tính `data-minlength`, `data-maxlength` (giới hạn nào có giá trị), `data-count-in`; trường có thêm validator kiểm tra độ dài (U203); help text được nối thêm câu giới hạn (U182) |
| Có trường `tags` và có giới hạn số thẻ | Thêm validator kiểm tra số thẻ (U183); help text = help text gốc + câu giới hạn số thẻ |
| Có trường `tags`, không có giới hạn, có help text gốc | Help text trở về giá trị gốc |

**Tùy chọn**
- Ghi chú: trường không nằm trong `default_fields()` gây `KeyError`, kể cả khi đã có trong cấu hình CfP.

---

<a id="u062"></a>

### U062 `FormLoggingMixin.form_valid`
`common/views/generic.py:134-168` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form | có / không có thay đổi |
| `skip_logging` | tham số | bool | True; False |
| lớp cha có `form_valid` | self | bool | có; không (dùng `_save_form`) |
| `self.object` | self | đối tượng | rỗng; mới tạo; đã lưu; có / không có `get_instance_data`, `log_action` |
| thông báo theo hành động | self | dict | có thông báo cho hành động hiện tại / không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Form được lưu; trả kết quả lưu (lớp cha hoặc `_save_form`) |
| `skip_logging` | Không thông báo, không ghi nhật ký |
| Có thông báo cho hành động | Thêm thông báo thành công |
| Form có thay đổi và đối tượng có `log_action` | Ghi nhật ký với hành động của view |
| — Đối tượng đã lưu trước đó và có `get_instance_data` | Nhật ký kèm dữ liệu cũ (đọc lại từ DB trước khi lưu) và dữ liệu mới |
| — Đối tượng mới | Nhật ký không kèm dữ liệu cũ / mới |
| Form không thay đổi | Không ghi nhật ký |

---

<a id="u063"></a>

### U063 `AsyncFileDownloadMixin._check_task_status`
`common/views/mixins.py:587-630` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `async_id` | tham số | str | — |
| trạng thái tác vụ | Celery | — | chưa xong; xong thất bại; xong thành công |
| kết quả tác vụ (id file) | Celery | — | rỗng; id không hợp lệ; file hợp lệ thuộc phiên; file không thuộc phiên / không có nội dung |
| header `HX-Request` | request | str | có (HTMX); không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Thành công chỉ khi tác vụ xong, không lỗi, và file tồn tại, có nội dung, thuộc phiên |
| HTMX, chưa xong | Fragment chờ (spinner) |
| HTMX, thành công | Fragment thành công có `download_url` = `<path>?cached_file=<id>` |
| HTMX, xong nhưng không thành công | Fragment lỗi có `back_url` |
| Không HTMX, thành công | Phản hồi tải file |
| Không HTMX, xong nhưng không thành công | Thông báo "Export failed. Please try again."; chuyển hướng tới trang lỗi |
| Không HTMX, chưa xong | Trang chờ |

---

<a id="u064"></a>

### U064 `QuestionView.form_valid`
`orga/views/cfp.py:415-462` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu hỏi | form | `Question` | tạo mới; sửa |
| `variant` | form | str | `choices` / `multiple_choice`; khác |
| `options` (file lựa chọn) | form | file hoặc rỗng | có; không |
| formset lựa chọn | self | formset | không đổi; có dòng thay đổi; hợp lệ / không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Biến thể có lựa chọn, có file lựa chọn và có dòng lựa chọn thay đổi | Thông báo "You cannot change the options and upload an option file at the same time."; hiển thị lại form |
| Biến thể có lựa chọn, không có file, formset không hợp lệ | Hiển thị lại form |
| Còn lại | Lưu câu hỏi (gắn sự kiện) |
| Biến thể có lựa chọn, không có file | Lưu thêm các lựa chọn từ formset |
| Tạo mới | Ghi nhật ký `.create` |
| Sửa | Ghi nhật ký `.update` kèm dữ liệu cũ và mới |

---

<a id="u065"></a>

### U065 `EventDashboardView.get_context_data`
`orga/views/dashboard.py:314-466` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ngày hôm nay so với sự kiện | môi trường / DB | date | trước ngày bắt đầu; sau ngày kết thúc; đang diễn ra (1 ngày / nhiều ngày) |
| số slot, bài theo trạng thái | DB | int | 0; > 0 |
| số diễn giả | DB | int | 0 (dùng số người nộp); > 0 |
| số thư đã gửi | DB | int | — |
| quyền sửa sự kiện | DB | bool | — |
| sự kiện công khai | DB | bool | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `tiles` gồm các ô CfP, ô thư đã gửi (ưu tiên 80), ô review, ô plugin; sắp theo ưu tiên (thiếu hoặc 0 tính là 100) |
| Trước sự kiện | Ô "days until event start" (ưu tiên 10) |
| Sau sự kiện | Ô "days since event end" (ưu tiên 80) |
| Đang diễn ra nhiều ngày | `running_day`, `running_day_total` |
| Có slot hoặc bài chấp nhận | Ô "sessions" = số slot, hoặc chấp nhận + xác nhận; chú giải confirmed / unconfirmed |
| Có bài | Ô "proposals" kèm chú giải accepted / rejected |
| Có diễn giả | Ô "speakers" (ưu tiên 56) |
| Không có | Ô "submitters" (ưu tiên 60) |
| Có quyền sửa và sự kiện chưa công khai | `activation_blockers` = danh sách rào cản công khai; ngược lại `[]` |
| Luôn luôn | `attention_items` theo U053 |

---

<a id="u066"></a>

### U066 `create_submission`
`submission/domain/submission.py:36-103` · hàm · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | trạng thái `DRAFT`; `SUBMITTED`; khác; mới / đã lưu; có / không có ảnh; có / không có mã truy cập |
| `user` | tham số | `User` | — |
| `orga` | tham số | bool | — |
| `speakers`, `tags`, `invite_addresses` | tham số | tuple | rỗng; có |
| `send_initial_mails` | tham số | bool | False; True |
| plugin | tín hiệu | — | từ chối (`SubmissionError`); không |

**Output**: `submission`

| Điều kiện | Kết quả |
|---|---|
| Trạng thái không phải `DRAFT` / `SUBMITTED` và plugin từ chối | `SubmissionError` |
| Còn lại | Lưu bài (nếu mới); đồng bộ slot; đặt tag nếu có; thêm diễn giả; ghi nhật ký `.create` (bỏ qua nếu nháp); xử lý lời mời |
| — Không phải nháp | Gửi tín hiệu đổi trạng thái (cũ = `None`) |
| — Có ảnh | Xử lý ảnh |
| — Có mã truy cập, không phải nháp | Dùng một lượt mã (U304) |
| — `send_initial_mails` | Xếp hàng thư xác nhận |

---

<a id="u067"></a>

### U067 `SubmissionOrgaForm._configure_attendee_signup_required`
`submission/interfaces/forms/submission.py:419-454` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tính năng `attendee_signup` | DB | bool | tắt; bật |
| trường `attendee_signup_required` | form | — | có; không |
| track / loại bài của bài | DB | — | có / không; có / không yêu cầu đăng ký |
| bài | self | `Submission` | mới; đã lưu với giá trị `True` / `False` / `None` |

**Output**: form đã cấu hình

| Điều kiện | Kết quả |
|---|---|
| Tính năng tắt | Bỏ trường |
| Không có trường | Không đổi |
| Còn lại | Lựa chọn `unknown` "Default (currently: <Requires signup / No signup>)", `true` "Requires signup", `false` "No signup"; mặc định là "Requires signup" khi track hoặc loại bài yêu cầu đăng ký |
| — Bài đã lưu, giá trị `True` | Giá trị đầu `"true"` |
| — Bài đã lưu, giá trị `False` | Giá trị đầu `"false"` |
| — Còn lại | Giá trị đầu `"unknown"` |

---

<a id="u068"></a>

### U068 `Answer.answer_string`
`submission/models/question.py:532-556` · thuộc tính · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| kiểu câu hỏi | DB | str | `number` / `string` / `text` / `url`; `boolean`; `date`; `datetime`; `file`; lựa chọn |
| `answer` | DB | str | rỗng; ISO hợp lệ (có / không múi giờ); không hợp lệ |
| `boolean_answer` | DB | bool hoặc `None` | True; False; `None` |
| tệp | DB | — | có; không |
| lựa chọn đã chọn | DB | list | — |

**Output**: str

| Điều kiện | Kết quả |
|---|---|
| Kiểu văn bản / số / URL | `answer`, rỗng thì `""` |
| `boolean` | "Yes" / "No" / `""` |
| `date` hợp lệ | Ngày định dạng ngắn |
| `datetime` hợp lệ | Ngày giờ ngắn theo múi giờ sự kiện (không có múi giờ thì coi là giờ sự kiện) |
| `date` / `datetime` không hợp lệ | `answer` nguyên bản |
| `file` | URL tệp, không có thì `""` |
| Lựa chọn | Các lựa chọn nối bằng ", " |

---

<a id="u069"></a>

### U069 `ProfileView.post`
`cfp/views/user.py:140-199` · phương thức (view) · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `POST["form"]` | request | str | `"cancel_email_change"`; tên form khác |
| form đăng nhập | request | form | không được gửi; gửi và hợp lệ; gửi và không hợp lệ. Khi hợp lệ: có / không yêu cầu đổi email; có / không đổi `contact_email` |
| form hồ sơ | request | form | tương tự; hợp lệ thì có / không có thay đổi |
| form câu hỏi | request | form | tương tự; hợp lệ thì có / không có thay đổi |

**Output** (xét theo thứ tự)

| Điều kiện | Kết quả |
|---|---|
| `form` = `"cancel_email_change"` | Hủy yêu cầu đổi email; thông báo đã hủy; chuyển về trang hồ sơ |
| Form đăng nhập được gửi và hợp lệ | Lưu. Nếu có yêu cầu đổi email: thông báo đã gửi thư xác nhận tới email mới. Nếu đổi `contact_email`: ghi nhật ký `pretalx.user.profile.update` |
| Form hồ sơ được gửi và hợp lệ | Lưu. Nếu có thay đổi: ghi nhật ký cập nhật hồ sơ |
| Form câu hỏi được gửi và hợp lệ | Lưu câu trả lời. Nếu có thay đổi: ghi nhật ký với câu trả lời cũ và mới |
| Ba trường hợp lưu ở trên | Thông báo "đã lưu" và chuyển về trang hồ sơ |
| Không form nào hợp lệ | Hiển thị lại trang hồ sơ kèm lỗi của form |

**Tùy chọn**
- Toàn bộ thao tác chạy trong một transaction.

---

<a id="u070"></a>

### U070 `HierarkeyMixin.save`
`common/forms/mixins.py:113-147` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `Meta.hierarkey_fields` | self | list tên cài đặt | — |
| giá trị đã làm sạch của mỗi cài đặt | self | — | file mới tải lên; file đã lưu (không đổi); rỗng ở trường file; `None`; giá trị thường bằng / khác giá trị đang lưu |
| file cũ của cài đặt | DB / storage | file hoặc không có | có; không; xóa file lỗi `OSError` |

**Output** (cài đặt của sự kiện và file trong storage)

| Điều kiện | Kết quả |
|---|---|
| File mới tải lên | Xóa file cũ nếu có; lưu file mới với tên mới; ghi cài đặt trỏ tới file mới |
| File đã lưu, không đổi | Không thay đổi |
| Trường file và giá trị rỗng | Xóa file cũ nếu có; xóa cài đặt |
| Giá trị `None` | Xóa cài đặt |
| Giá trị khác giá trị đang lưu | Ghi giá trị mới |
| Giá trị bằng giá trị đang lưu | Không ghi |
| Xóa file cũ bị lỗi | Ghi log lỗi, tiếp tục xử lý |

---

<a id="u071"></a>

### U071 `ProfilePictureWidget.picture_options`
`common/forms/widgets.py:699-745` · thuộc tính (cached) · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.current_picture` | self | ảnh hoặc rỗng | rỗng; có nhưng không có file; có file |
| `self.user` | self | `User` hoặc rỗng | có; không |
| `self.upload_only` | self | bool | True; False |
| các ảnh của người dùng | DB | list `ProfilePicture` | rỗng; có ảnh (chỉ xét ảnh có file) |
| số sự kiện dùng mỗi ảnh | DB | int | 0; 1; > 1 |
| ảnh thu nhỏ | DB | URL hoặc rỗng | có; không |

**Output**: dict `{current_picture, other_pictures}`

| Điều kiện | Kết quả |
|---|---|
| Có ảnh hiện tại có file | `current_picture` = `{pk, url, thumbnail_url}`; `thumbnail_url` là ảnh thu nhỏ, không có thì dùng `url` |
| Không có | `current_picture` = `None` |
| Không có người dùng, hoặc chỉ cho tải lên | `other_pictures` = `[]` |
| Còn lại | `other_pictures` = mọi ảnh có file của người dùng, mới cập nhật trước; mỗi ảnh có `pk`, `url`, `thumbnail_url`, `label`, `is_current` |
| Ảnh dùng ở đúng 1 sự kiện | `label` = tên sự kiện đó |
| Ảnh dùng ở > 1 sự kiện | `label` = "<n> events" |
| Ảnh không dùng ở sự kiện nào | `label` = `""` |
| Ảnh trùng ảnh hiện tại | `is_current` truthy |

---

<a id="u072"></a>

### U072 `SessionMiddleware.process_response`
`common/middleware/domains.py:29-69` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.session` | request | phiên hoặc không có | không có thuộc tính phiên; có |
| cookie phiên trong request | request | — | có; không |
| trạng thái phiên | request | — | rỗng / không rỗng; đã truy cập / chưa; đã sửa / chưa |
| `SESSION_SAVE_EVERY_REQUEST` | môi trường | bool | True; False |
| hết hạn khi đóng trình duyệt | request | bool | True; False |
| `response.status_code` | tham số | int | 500; khác |
| lưu phiên | DB | — | thành công; `UpdateError` (phiên đã bị xóa) |

**Output** (phản hồi được sửa và trả về)

| Điều kiện | Kết quả |
|---|---|
| Request không có phiên | Phản hồi không đổi |
| Có cookie phiên và phiên rỗng | Xóa cookie phiên; dừng |
| Phiên đã được truy cập | Thêm `Cookie` vào header `Vary` |
| Phiên đã sửa hoặc cấu hình lưu mỗi request, và mã phản hồi khác 500 | Lưu phiên (tạo phiên mới nếu gặp `UpdateError`); đặt cookie phiên với tên miền phù hợp, `secure` khi dùng HTTPS, `max_age`/`expires` theo thời hạn phiên (không đặt nếu phiên hết hạn khi đóng trình duyệt) |
| Mã phản hồi 500 | Không lưu phiên, không đặt cookie |

---

<a id="u073"></a>

### U073 `LogMixin.get_instance_data`
`common/models/mixins.py:128-169` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các trường của model | self | — | trường bị loại (`created`, `updated`, `is_active`, `last_login`, `user`, `event`, `code`, tên nhạy cảm, tên chứa `thumbnail`, `auto_now`, `auto_now_add`); khóa ngoại; `FileField`; `UUIDField`; trường khác |
| giá trị mỗi trường | self | — | rỗng; có giá trị |

**Output**: dict tên trường → giá trị

| Điều kiện | Kết quả |
|---|---|
| Trường bị loại | Không có trong dict |
| Khóa ngoại | Giá trị khóa (id), không nạp đối tượng |
| `FileField` | Tên file; `None` nếu không có file |
| `UUIDField` | Chuỗi UUID; `None` nếu rỗng |
| Trường khác | Giá trị đã chuyển sang dạng ghi nhật ký được |

**Tùy chọn**
- Ghi chú: không xét quan hệ nhiều-nhiều.

---

<a id="u074"></a>

### U074 `XLSXSerializer.format_value`
`common/tables/export.py:226-247` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | list / tuple / set (phần tử bool, `None`, khác); `datetime`; `date` năm < 1900 / ≥ 1900; `time`; `None`; bool, int, float, `Decimal`; kiểu khác |
| `self.options["list_delimiter"]` | self | str | như U135 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| list / tuple / set | Chuỗi nối các phần tử bằng dấu phân cách; phần tử bool → `"Yes"`/`"No"`, `None` → `""`, phần tử khác định dạng đệ quy |
| `datetime` | Đổi sang múi giờ sự kiện trước khi xét tiếp |
| `date` / `datetime` năm < 1900 | Chuỗi ISO |
| `None`, bool, số, `date`, `time` | Giữ nguyên kiểu |
| Còn lại | `str(value)` |

---

<a id="u075"></a>

### U075 `log_initial`
`common/text/console.py:91-136` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| UID tiến trình | môi trường | int | 0 (root); khác; hệ điều hành không có `geteuid` |
| `CONFIG_FILES` | cấu hình | list | không có / rỗng; có |
| `DATABASES["default"]` | cấu hình | dict | có `NAME`, `ENGINE`; rỗng |
| `PLUGINS` | cấu hình | list | rỗng; ngắn (1 dòng); dài (> 92 ký tự) |
| `DEBUG` | cấu hình | bool | True; False |

**Output** (in ra terminal)

| Điều kiện | Kết quả |
|---|---|
| Chạy với quyền root | In đậm "You are running pretalx as root, why?" |
| Không có `geteuid` | Bỏ qua kiểm tra root |
| Không có `CONFIG_FILES` | Không in gì thêm |
| Còn lại | In một hộp gồm logo bên trái và các dòng: phiên bản (đậm), Settings, Database `<tên> (<backend>)`, Logging, Python, Source |
| Có plugin | Thêm dòng `Plugins:` (ngắt dòng ở 92 ký tự, dòng sau thụt 11 khoảng trắng) |
| `DEBUG` | Thêm dòng đậm "DEVELOPMENT MODE, DO NOT USE IN PRODUCTION!" |

---

<a id="u076"></a>

### U076 `update_check`
`common/update_check.py:63-118` · hàm (tác vụ nền) · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `update_check_enabled` | DB (cài đặt toàn cục) | bool | True; False |
| `update_check_id` | DB | str | có; chưa có |
| tham số dòng lệnh | môi trường | list | chứa `runserver` / `devserver`; không |
| số sự kiện, danh sách plugin | DB / môi trường | — | — |
| phản hồi máy chủ cập nhật | mạng | — | lỗi kết nối; mã ≠ 200; 200 với JSON (có / không có bản cập nhật cho pretalx hoặc plugin) |
| `update_check_result` trước đó | DB | dict | trùng / khác kết quả mới |

**Output** (cài đặt toàn cục và email)

| Điều kiện | Kết quả |
|---|---|
| Tắt kiểm tra | Không làm gì |
| Chưa có mã | Tạo mã UUID hex và lưu |
| Chạy server phát triển | Lưu thời điểm; kết quả `{"error": "development"}`; không gửi request |
| Lỗi kết nối | Lưu thời điểm; kết quả `{"error": "unavailable"}` |
| Mã ≠ 200 | Lưu thời điểm; kết quả `{"error": "http_error"}` |
| Mã 200 | Lưu thời điểm; `update_check_result_warning` = có bản cập nhật (pretalx hoặc plugin bất kỳ); kết quả = JSON nhận được |
| Có bản cập nhật và kết quả khác lần trước | Gửi email thông báo cập nhật |
| Luôn luôn (khi gửi) | Payload gồm mã, phiên bản, phiên bản Python, thông tin CSDL, số sự kiện (tổng, công khai), plugin và phiên bản |

---

<a id="u077"></a>

### U077 `save_draft`
`mail/domain/queue.py:25-59` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `mail` | tham số | `QueuedMail` chưa lưu | có / không có `to` sẵn |
| `to` | tham số | str hoặc `None` | — |
| `to_speakers` | tham số | iterable hoặc `None` | `None`; có diễn giả có / không có email hiệu lực |
| `submissions` | tham số | iterable hoặc rỗng | — |
| `attachments` | tham số | list hoặc `None` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Diễn giả không có email | Ghi nhật ký `pretalx.mail.skipped` (kèm tiêu đề) cho diễn giả đó, cảnh báo log, loại khỏi danh sách |
| `to` khác `None` | Ghi đè `mail.to` |
| Không có `to` và không còn diễn giả | `None`, không lưu |
| `attachments` khác `None` | Ghi đè tệp đính kèm |
| Còn lại | Lưu thư mới ở trạng thái nháp; gắn diễn giả và bài; trả `mail` |

---

<a id="u078"></a>

### U078 `resolve_envelope`
`mail/domain/smtp.py:102-127` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` hoặc `None` | `None`; có |
| `reply_to` | tham số | list, chuỗi phẩy ngăn cách, hoặc rỗng | — |
| cài đặt mail của sự kiện | DB | dict | `smtp_use_custom`; `mail_from` (rỗng / có); `reply_to` (rỗng / có) |
| `event.email`, `event.name` | DB | str | — |
| `MAIL_FROM` | cấu hình | str | — |

**Output**: `(người gửi, list reply_to, backend)`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `reply_to` đổi thành list, bỏ phần tử rỗng |
| Không có sự kiện | Người gửi = `"pretalx" <MAIL_FROM>`; backend mặc định |
| Có sự kiện | Backend theo U243; người gửi hiển thị tên sự kiện |
| — Dùng SMTP riêng và có `mail_from` | Địa chỉ gửi = `mail_from` |
| — Còn lại | Địa chỉ gửi = `MAIL_FROM` |
| — `reply_to` rỗng | Dùng `reply_to` của cài đặt sự kiện |
| — Vẫn rỗng và địa chỉ gửi là `MAIL_FROM` | `reply_to` = [email của sự kiện] (kèm tên sự kiện) |

---

<a id="u079"></a>

### U079 `MailSettingsForm.clean`
`mail/interfaces/forms/config.py:92-146` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `smtp_password` | form | str | chuỗi giữ chỗ; rỗng (có / không có `smtp_username`); mật khẩu mới |
| `smtp_use_custom` | form | bool | True; False |
| `smtp_host` | form | str | rỗng; host cục bộ (`127.0.0.1`, `::1`, `[::1]`, `localhost`, `localhost.localdomain`); host khác |
| `mail_from` | form | str | rỗng; có |
| `smtp_use_tls`, `smtp_use_ssl` | form | bool | cả hai; một; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mật khẩu là chuỗi giữ chỗ, hoặc rỗng mà có tên đăng nhập | Giữ mật khẩu đã lưu |
| Không dùng SMTP riêng | Không kiểm tra thêm |
| Thiếu `smtp_host` | Lỗi bắt buộc ở `smtp_host` |
| Thiếu `mail_from` | Lỗi "You have to provide a sender address if you use a custom SMTP server." |
| Bật cả TLS và SSL | Lỗi ở `smtp_use_tls` "You can activate either SSL or STARTTLS security, but not both …" |
| Không mã hóa và host không cục bộ (kể cả rỗng) | Lỗi ở `smtp_host` "You have to activate either SSL or STARTTLS security if you use a non-local mailserver …" |

---

<a id="u080"></a>

### U080 `User.get_permissions_for_event`
`person/models/user.py:334-371` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| bộ nhớ đệm quyền của sự kiện | self | dict | chưa có; có `permissions` |
| là quản trị viên | self | bool | True; False |
| các nhóm của người dùng | DB | list | khác tổ chức; cùng tổ chức (mọi sự kiện / có / không có sự kiện này); reviewer (giới hạn / không giới hạn track); không phải reviewer |

**Output**: `set` quyền

| Điều kiện | Kết quả |
|---|---|
| Đã có trong bộ nhớ đệm | Tập quyền đã lưu |
| Còn lại | Hợp quyền của các nhóm áp dụng cho sự kiện; cộng thêm tạo sự kiện, đổi nhóm, đổi thiết lập tổ chức / sự kiện, đổi bài nếu là quản trị viên (không có quyền review); lưu vào bộ nhớ đệm |
| — Có nhóm reviewer không giới hạn track | Bộ nhớ đệm ghi nhóm reviewer là "tất cả" |
| — Chỉ có nhóm reviewer giới hạn track | Bộ nhớ đệm ghi danh sách các nhóm đó |

---

<a id="u081"></a>

### U081 `_serialize_changes`
`schedule/domain/changes.py:16-60` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `changes` | tham số | dict `count`, `action`, `new_talks`, `canceled_talks`, `moved_talks` | danh sách rỗng / có |
| bài của slot mới / hủy | changes | — | có; `None` |
| mỗi mục đổi: bài, giờ cũ / mới, phòng cũ / mới, slot mới | changes | — | có; `None` (từng trường) |

**Output**: dict JSON được

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Giữ `count`, `action` |
| Slot mới / hủy | `{id, submission_code}` (mã bài hoặc `None`) |
| Mục đổi | `{submission_code, old_start, new_start (ISO hoặc None), old_room, new_room (pk hoặc None), new_info, new_slot_id (hoặc None)}` |

---

<a id="u082"></a>

### U082 `_overlapping_pks`
`schedule/domain/warnings.py:239-261` · generator · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `entries` | tham số | list `(pk, start, end)` | rỗng; có cặp chồng nhau; chỉ chạm mép; tách rời |
| `subset_pks` | tham số | set hoặc `None` | `None`; có |

**Output**: generator pk (hai khoảng chồng khi `start_a < end_b` và `start_b < end_a`)

| Điều kiện | Kết quả |
|---|---|
| `subset_pks` = `None` | Với mỗi cặp chồng nhau: cả hai pk (có thể lặp nếu chồng nhiều cặp) |
| Có `subset_pks` | Mỗi pk trong tập chồng với ít nhất một mục khác: một lần |
| Chỉ chạm mép (`end_a == start_b`) | Không tính là chồng |

---

<a id="u083"></a>

### U083 `available_submission_types_for_submitter`
`submission/domain/submission.py:685-724` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | CfP mở / đóng; hạn chung chưa đặt / chưa qua / đã qua |
| `access_code` | tham số | mã hoặc `None` | `None`; mã có loại bài riêng; mã không có loại bài riêng |
| `instance` | tham số | `Submission` hoặc `None` | `None` / chưa lưu; đã lưu ở `SUBMITTED`; đã lưu ở trạng thái khác |
| loại bài | DB | — | yêu cầu / không yêu cầu mã; hạn riêng chưa qua / đã qua / chưa đặt |

**Output**: `(QuerySet loại bài, giới hạn bởi mã)`

| Điều kiện | Kết quả |
|---|---|
| Bài đã lưu, không ở `SUBMITTED` hoặc CfP đóng | `(chỉ loại hiện tại, False)` |
| Mã có loại bài riêng | `(các loại của mã, True)` |
| Mã không có loại bài riêng | `(các loại không yêu cầu mã, False)` |
| Không mã, hạn chung chưa đặt / chưa qua | `(loại không yêu cầu mã, trừ loại đã qua hạn riêng, False)` |
| Không mã, hạn chung đã qua | `(loại không yêu cầu mã còn hạn riêng, False)` |
| — Bài đã lưu | Luôn kèm loại hiện tại |

---

<a id="u084"></a>

### U084 `ReviewScoreCategoryForm.clean`
`submission/interfaces/forms/review.py:196-219` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các trường `value_<id>` | form | số hoặc `None` | `None`; khác nhau; có giá trị trùng |
| nhãn của điểm mới `label_<id>` | form | str | rỗng (điểm bị bỏ qua); có |

**Output**: dữ liệu đã làm sạch

| Điều kiện | Kết quả |
|---|---|
| Có giá trị trùng (không tính `None` và điểm mới không có nhãn) | Lỗi "A score cannot be used twice in the same review category." ở từng trường trùng và lỗi chung |
| Còn lại | Không thêm lỗi |

---

<a id="u085"></a>

### U085 `widget_data`
`agenda/views/widget.py:74-127` · hàm (view) · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.method` | request | str | `OPTIONS`; khác |
| quyền `schedule.view_widget_schedule` | DB | bool | có; không |
| quyền `schedule.orga_view_schedule` | DB | bool | có; không |
| `version` | tham số, hoặc `?v=` | str | rỗng; `"wip"`; phiên bản có thật; phiên bản không có |
| lịch hiện tại của sự kiện | DB | `Schedule` hoặc `None` | có; `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Phương thức `OPTIONS` | JSON rỗng `{}`, kèm header CORS |
| Không có quyền xem widget | `Http404` |
| `version` = `"wip"` và không có quyền xem lịch của ban tổ chức | `Http404` |
| `version` = `"wip"` và có quyền | JSON dữ liệu của lịch đang soạn, gồm mọi bài |
| `version` khớp một lịch (không phân biệt hoa thường) | JSON dữ liệu của lịch đó |
| `version` rỗng hoặc không khớp, có lịch hiện tại | JSON dữ liệu của lịch hiện tại |
| Không xác định được lịch nào | `Http404` |
| Mọi phản hồi JSON | Có header `Access-Control-Allow-Origin: *` và `Access-Control-Allow-Headers` |

**Tùy chọn**
- Tác dụng phụ: phản hồi được cache (1 phút phía trình duyệt, 5 phút phía máy chủ) khi lịch công khai và có phiên bản.

---

<a id="u086"></a>

### U086 `ReviewViewSet.get_queryset`
`api/views/review.py:109-161` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không (khi sinh tài liệu API) |
| `request.user` | request | `User` | vô danh; đã đăng nhập |
| bài người dùng được xem | DB | tập `Submission` | — |
| tham số `expand` | request | danh sách trường | rỗng; bắt đầu bằng `submission`; `scores.category`; `submission.speakers`; `submission.track`; `submission.submission_type`; `user`; `submission.tags`; `submission.assigned_reviewers` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện, hoặc người dùng vô danh | Queryset rỗng |
| Còn lại | Queryset review của các bài người dùng được xem trong sự kiện, có kèm điểm, sắp tăng theo `pk`. Tập bản ghi không phụ thuộc `expand`; `expand` chỉ quyết định dữ liệu liên quan được nạp kèm |

---

<a id="u087"></a>

### U087 `check_system_email`
`common/checks.py:118-158` · hàm (Django system check) · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | list hoặc `None` | rỗng; có giá trị |
| `MAILERS["default"]["OPTIONS"]` | môi trường | dict hoặc không có | không có (không dùng SMTP); có |
| `host`, `port` trong OPTIONS | môi trường | str / int | rỗng; có giá trị |
| `use_tls`, `use_ssl` trong OPTIONS | môi trường | bool | không bật; bật một; bật cả hai |
| `settings.MAIL_FROM` | môi trường | str | rỗng; địa chỉ có `@`; chuỗi không chứa địa chỉ có `@` |

**Output** (danh sách thông báo; các dòng dưới có thể cùng xuất hiện)

| Điều kiện | Kết quả |
|---|---|
| `app_configs` có giá trị | `[]` |
| Có trường thiếu trong `mail.host`, `mail.port` (chỉ xét khi có OPTIONS), `mail.from` | WARNING `pretalx.W003` "Missing email configuration: <các trường thiếu, ngăn bởi dấu phẩy>" |
| Bật cả `use_tls` và `use_ssl` | ERROR `pretalx.E002` "Both mail.tls and mail.ssl are set, …" |
| `MAIL_FROM` có giá trị nhưng phần địa chỉ không có `@` | ERROR `pretalx.E003` "MAIL_FROM is set but does not contain a valid email address." |
| Không vi phạm gì | `[]` |

---

<a id="u088"></a>

### U088 `Command.build_cfp_stage`
`common/management/commands/create_test_event.py:168-229` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| số ngẫu nhiên | môi trường (Faker, `random`) | int | số bài talk 40–65; số workshop 13–20; số diễn giả từ tổng/1.8 đến tổng/1.1; số liên kết thêm 5–15 |
| hạn chót CfP | DB | datetime | trước hoặc sau thời điểm hiện tại |
| thời điểm hiện tại | môi trường | datetime | — |
| loại bài `talk`, `workshop` | DB | `SubmissionType` | phải tồn tại |

**Output** (dữ liệu được tạo trong DB)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tạo 53–85 bài: số talk và workshop như đã chọn ngẫu nhiên, thứ tự xáo trộn |
| Luôn luôn | Tạo số diễn giả như đã chọn; một số diễn giả có nhiều bài |
| Luôn luôn | Thời điểm nộp không muộn hơn `min(hiện tại, hạn chót)`: khoảng 10% trong 7–20 ngày trước mốc đó, 5% trong 3–7 ngày, 5% trong 1–3 ngày, phần còn lại trong ngày cuối |
| Luôn luôn | Thêm 5–15 lần gán một diễn giả ngẫu nhiên vào một bài ngẫu nhiên |
| Thiếu loại bài `talk` hoặc `workshop` | Ngoại lệ `DoesNotExist` |

---

<a id="u089"></a>

### U089 `EventMiddleware._handle_domain`
`common/middleware/event.py:186-228` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tên URL | tham số `url` | str | thuộc danh sách cho phép mọi tên miền; khác |
| đường dẫn | request | str | bắt đầu `/api/`; bắt đầu `/orga`; khác |
| `host`, `port` của request | request | str | trùng tên miền / cổng mặc định (`SITE_NETLOC`); khác; là host cục bộ |
| `DEBUG` | cấu hình | bool | True; False |
| `request.event` | request | `Event` hoặc rỗng | có; không |
| sự kiện gắn với tên miền riêng | DB | queryset | rỗng; có sự kiện công khai; chỉ có sự kiện không công khai |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tên URL cho phép mọi tên miền, hoặc đường dẫn `/api/` | `None` (cho đi tiếp) |
| Luôn luôn (khi qua dòng trên) | `request.uses_custom_domain` = True khi không ở tên miền mặc định, không DEBUG và không phải host cục bộ; ngược lại False |
| Có sự kiện | Kết quả của `_handle_event_domain` |
| Không có sự kiện, không dùng tên miền riêng | `None` |
| Tên miền riêng, đường dẫn `/orga` | Chuyển hướng tới cùng đường dẫn trên `SITE_URL` |
| Tên miền riêng có sự kiện công khai | Gắn `request.custom_domain_events`; chuyển hướng tới trang chính của sự kiện công khai đầu tiên |
| Tên miền riêng có sự kiện nhưng không công khai | Gắn `request.custom_domain_events`; `None` |
| Tên miền riêng không khớp sự kiện nào | `DisallowedHost("Unknown host: <host>")` |

---

<a id="u090"></a>

### U090 `PretalxTable.order_by` (setter)
`common/tables/table.py:305-335` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str (phẩy ngăn cách), list/tuple, hoặc `None` | `None`; tên cột sắp xếp được; tên không tồn tại / không sắp xếp được; 1 cột; nhiều cột |
| `self._ordering_applied` | self | bool | True; False |
| `self._order_by` hiện tại | self | tuple | < 2 mức; ≥ 2 mức |

**Output** (`self._order_by`)

| Điều kiện | Kết quả |
|---|---|
| `_ordering_applied` = False | Dùng setter mặc định của django_tables2 (có sắp xếp lại dữ liệu) |
| `_ordering_applied` = True | Không sắp xếp lại dữ liệu; chỉ đổi giá trị hiển thị |
| — `value` = `None` | `_order_by` rỗng |
| — Luôn luôn | Chỉ giữ cột có trong bảng và sắp xếp được |
| — Còn đúng 1 cột hợp lệ và thứ tự cũ có ≥ 2 mức | Cột mới làm mức chính, nối các mức phụ cũ không trùng cột, tối đa `MAX_SORT_LEVELS` mức |
| — Còn lại | `_order_by` = các cột hợp lệ |

---

<a id="u091"></a>

### U091 `PretalxTable._set_columns`
`common/tables/table.py:385-413` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `selected_columns` | tham số | list tên cột | rỗng; tên có trong bảng; tên không tồn tại; cột chỉ dùng khi xuất |
| `self.for_export` | self | bool | True; False |
| `self.exempt_columns` | self | list | cột luôn hiển thị |
| cột `pk`, `actions` | self | — | có / không có trong bảng |

**Output** (trạng thái bảng)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Cột hợp lệ = cột được chọn có trong bảng, và (đang xuất hoặc không phải cột chỉ dùng khi xuất) |
| Cột hợp lệ hoặc cột miễn trừ | Hiện |
| Cột khác | Ẩn |
| Luôn luôn | `sequence` = cột hợp lệ theo thứ tự chọn, rồi các cột còn lại |
| Có cột `pk` | `pk` đứng đầu |
| Có cột `actions` | `actions` đứng cuối |
| Luôn luôn | Xóa cache `export_columns` |

---

<a id="u092"></a>

### U092 `PretalxTable._merge_ordering`
`common/tables/table.py:518-528` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `new_ordering` | tham số | list hoặc `None` | `None` / rỗng; 1 mức; ≥ 2 mức; có phần tử rỗng |
| `saved_ordering` | tham số | list hoặc `None` | `None` / rỗng; 1 mức; ≥ 2 mức; có phần tử rỗng |

**Output**: list (phần tử rỗng đã bị bỏ)

| Điều kiện | Kết quả |
|---|---|
| Một trong hai rỗng | `new_ordering` đã lọc |
| Mới có ≥ 2 mức, hoặc đã lưu chỉ có 1 mức | `new_ordering`, tối đa `MAX_SORT_LEVELS` mức |
| Mới có 1 mức, đã lưu có ≥ 2 mức | `[mức mới, các mức đã lưu từ mức thứ 2]`, tối đa `MAX_SORT_LEVELS` mức |

---

<a id="u093"></a>

### U093 `PretalxTable.configure`
`common/tables/table.py:530-578` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| header `HX-Pretalx-Print` | request | str | có; không |
| tham số `print` | request | list tên cột | rỗng; có tên hợp lệ / không |
| người dùng | request | `User` | đã đăng nhập; ẩn danh |
| tham số thứ tự trên URL | request | list | không có; có (hợp lệ / không) |
| tùy chọn đã lưu: thứ tự, cột, số dòng | DB | — | có; không; thứ tự chứa cột đã bị xóa |
| `self.default_columns` | self | list | — |

**Output**: số dòng mỗi trang (`page_size`) hoặc `None`, kèm thay đổi trạng thái

| Điều kiện | Kết quả |
|---|---|
| Ẩn danh | Không đọc / lưu tùy chọn; trả `None` |
| Đăng nhập, có thứ tự trên URL | Gộp với thứ tự đã lưu (U092), lọc hợp lệ (U186); nếu còn hợp lệ thì lưu lại vào tùy chọn |
| Đăng nhập, không có thứ tự trên URL | Dùng thứ tự đã lưu sau khi lọc hợp lệ |
| Đăng nhập | Trả `page_size` đã lưu (có thể `None`) |
| Có header in và tham số `print` hợp lệ | Cột hiển thị = các cột in đó |
| Còn lại | Cột = cột đã lưu, không có thì cột mặc định |
| Có thứ tự hợp lệ | Dữ liệu được sắp theo thứ tự đó (U033); `_order_by` cập nhật; `_ordering_applied` = True |

---

<a id="u094"></a>

### U094 `shortlink_view`
`common/views/shortlink.py:17-46` · hàm (view) · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `code` | tham số (URL) | str | mã bài nộp; mã hồ sơ diễn giả; mã người dùng; không khớp |
| quyền của người dùng hiện tại | DB | — | quyền ban tổ chức xem bài; xem bài công khai; quản trị người dùng; xem hồ sơ (ban tổ chức / công khai); là chủ hồ sơ; không có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Bài nộp + quyền ban tổ chức | Chuyển tới trang bài phía ban tổ chức |
| Bài nộp + quyền xem công khai | Chuyển tới trang công khai của bài |
| Hồ sơ diễn giả (mới nhất trước) + quyền quản trị tài khoản của hồ sơ | Chuyển tới trang quản trị người dùng |
| Hồ sơ + quyền ban tổ chức xem hồ sơ | Chuyển tới trang hồ sơ phía ban tổ chức |
| Hồ sơ của chính người dùng | Chuyển tới trang người dùng của sự kiện |
| Hồ sơ + quyền xem công khai | Chuyển tới trang công khai của diễn giả |
| Mã người dùng + quyền quản trị | Chuyển tới trang quản trị người dùng |
| Còn lại | `Http404` |

---

<a id="u095"></a>

### U095 `_scan_markdown_state`
`mail/domain/preview.py:27-41` · hàm · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | str | rỗng; có `` ` ``, `](`, `)`, xuống dòng |
| `state` | tham số | trạng thái | văn bản; trong mã; trong đích liên kết |

**Output**: trạng thái sau khi đọc hết `text`

| Điều kiện | Kết quả |
|---|---|
| `text` rỗng | `state` ban đầu |
| Gặp xuống dòng | Về trạng thái văn bản |
| Trong mã, gặp `` ` `` | Về văn bản |
| Trong đích liên kết, gặp `)` | Về văn bản |
| Ở văn bản, gặp `` ` `` | Vào trạng thái mã |
| Ở văn bản, gặp `(` ngay sau `]` | Vào trạng thái đích liên kết |
| Ký tự khác | Giữ trạng thái |

---

<a id="u096"></a>

### U096 `send_draft`
`mail/domain/send.py:53-108` · hàm · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `mail` | tham số | `QueuedMail` | chưa lưu; trạng thái `SENT` / `SENDING`; nháp |
| `mail.event` | DB | `Event` hoặc rỗng | có; không (thư hệ thống) |
| xử lý tín hiệu trước gửi | plugin | — | không làm gì; tự gửi (đặt `sent` / trạng thái) |
| hàng đợi tác vụ | môi trường | — | đưa vào được; lỗi `OSError` / `OperationalError` |
| `requestor`, `orga` | tham số | `User` hoặc `None`, bool | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thư chưa lưu | `RuntimeError("send_draft requires a persisted mail")` |
| Thư `SENT` / `SENDING` | `ValidationError` "This email has been sent already. It cannot be sent again." |
| Có sự kiện | Gửi tín hiệu trước gửi (lỗi của plugin không làm hỏng luồng) |
| Plugin đã gửi thư | Nếu có `sent` mà chưa `SENT` thì đặt `SENT` và lưu; dừng |
| Còn lại | Trạng thái = `SENDING`, xóa thông tin lỗi cũ, lưu; đưa tác vụ gửi vào hàng đợi |
| Đưa vào hàng đợi lỗi | Thư bị đánh dấu thất bại; dừng |
| Đưa vào hàng đợi được | Ghi nhật ký `pretalx.mail.sent` (người nhận + email); có sự kiện thì gửi tín hiệu sau gửi |

---

<a id="u097"></a>

### U097 `MailDetailForm.save`
`mail/interfaces/forms/queued_mail.py:48-76` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| trường thay đổi | form | list | không đổi; đổi `text`; đổi `to` |
| `to` mới | form | str phẩy ngăn cách | rỗng; có địa chỉ trùng email diễn giả của sự kiện; địa chỉ lạ; trùng lặp / khác hoa thường / khoảng trắng |

**Output**: thư đã lưu

| Điều kiện | Kết quả |
|---|---|
| Đổi `text` | Xóa bản HTML đã lưu (`text_html` = `None`) trước khi lưu |
| Luôn luôn | Lưu thư |
| Đổi `to` | Địa chỉ chuẩn hóa (bỏ khoảng trắng, chữ thường, bỏ trùng); địa chỉ khớp diễn giả → thêm diễn giả vào người nhận và bỏ khỏi `to`; `to` = các địa chỉ còn lại (hoặc `""`); lưu lại |

---

<a id="u098"></a>

### U098 `QuestionView.base_search_url`
`orga/views/cfp.py:361-381` · thuộc tính (cached) · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object` | self | `Question` hoặc rỗng | rỗng; đối tượng `reviewer`; `submission`; `speaker` |
| `role` | request (GET) | str | `accepted`; `confirmed`; khác / rỗng |
| `track`, `submission_type` | request (GET) | str | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có câu hỏi hoặc câu hỏi cho người review | `None` |
| Câu hỏi về bài | `"<URL bài>?"` + (`role=accepted` → `state=accepted&state=confirmed&`; `role=confirmed` → `state=confirmed&`) + `track=<…>&` nếu có + `submission_type=<…>&` nếu có + `question_<id>=` |
| Câu hỏi về diễn giả | `"<URL diễn giả>?question_<id>="` |

---

<a id="u099"></a>

### U099 `BulkTagging.post`
`orga/views/review.py:408-450` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form tag (`tags`, `action`) | request | — | không hợp lệ; `action` = `add`; khác (xóa) |
| khóa `s-<mã>` = `on` | request (POST) | — | không có; có |
| bài theo mã | DB | — | trong phạm vi view / không |
| `next` hợp lệ | request | str | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form tag không hợp lệ | Thông báo lỗi; hiển thị lại trang |
| Không chọn bài | Cảnh báo "No proposals were selected."; hiển thị lại trang |
| `add` | Thêm tag cho các bài; "Added tags to <n> proposals." (nếu n > 0) |
| Khác | Gỡ tag khỏi các bài; "Removed tags from <n> proposals." (nếu n > 0) |
| Có `next` | Chuyển hướng tới `next` |
| Không | Hiển thị lại trang |

---

<a id="u100"></a>

### U100 `get_all_talk_warnings`
`schedule/domain/warnings.py:171-236` · hàm · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | `Schedule` | không / có slot có bài, giờ, phòng |
| `filter_updated` | tham số | datetime hoặc `None` | `None` (quét toàn bộ); có (chỉ slot cập nhật từ thời điểm đó) |
| tính năng `attendee_signup` | DB | bool | — |
| CfP yêu cầu lịch rảnh | DB | bool | — |

**Output**: dict `{slot: [cảnh báo]}`

| Điều kiện | Kết quả |
|---|---|
| Không có slot cần xét | `{}` |
| Còn lại | Mỗi slot cần xét có cảnh báo (theo U028) thì có mặt; slot không cảnh báo thì không |
| — Quét toàn bộ | Phát hiện chồng giờ cả với giờ nghỉ |
| — Có `filter_updated` | Phát hiện chồng giờ của các slot đã cập nhật với mọi slot khác trong lịch |
| — CfP yêu cầu lịch rảnh | Có xét lịch rảnh diễn giả |

---

<a id="u101"></a>

### U101 `get_line_parts`
`agenda/views/ascii.py:111-124` · hàm · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start1`, `end1`, `run1` | tham số | slot hoặc `None` | có bài bắt đầu / kết thúc / đang chạy ở phòng trái; `None` |
| `start2`, `end2`, `run2` | tham số | slot hoặc `None` | tương tự cho phòng phải |
| `fill_char` | tham số | str 1 ký tự | `"-"` hoặc `" "` |

**Output**

Kết quả là danh sách gồm đúng một ký tự nối giữa hai phòng. Thứ tự ưu tiên từ trên xuống.

| Điều kiện | Kết quả |
|---|---|
| `run1` có và (`start2` hoặc `end2` có) | `["├"]` |
| `run2` có và (`start1` hoặc `end1` có) | `["┤"]` |
| Có ít nhất một trong `start1`, `start2`, `end1`, `end2` | Ký tự giao nhau tương ứng với tổ hợp các điểm đầu/cuối đó |
| `run1` hoặc `run2` có | `["│"]` (ký tự dọc) |
| Tất cả rỗng | `[fill_char]` |

---

<a id="u102"></a>

### U102 `ScheduleView.get`
`agenda/views/schedule.py:143-172` · phương thức · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| header `Accept` | request | str | rỗng; `*/*`; có `text/html`; có `text/plain`; có `application/xml` hoặc `text/xml`; có `application/json`; giá trị khác |
| `self.is_html_export` | self | bool | chỉ True khi chạy lệnh xuất HTML |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đang xuất HTML tĩnh | Trang HTML |
| `Accept` rỗng hoặc đúng `*/*` | Lịch dạng văn bản |
| Chấp nhận `text/html` (kể cả qua `*/*` trong danh sách) | Trang HTML |
| Chấp nhận `text/plain` | Lịch dạng văn bản |
| Chấp nhận `application/xml` hoặc `text/xml` | Chuyển hướng 303 tới URL xuất Frab XML |
| Chấp nhận `application/json` | Chuyển hướng 303 tới URL xuất Frab JSON |
| Còn lại | Trang HTML |

---

<a id="u103"></a>

### U103 `get_font_definitions`
`common/fonts.py:23-60` · hàm · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `fonts` | tham số | dict tên font → dict biến thể | — |
| `selected_fonts` | tham số | iterable tên font | rỗng; tên có trong `fonts`; tên không có |
| mỗi biến thể | tham số | tên biến thể → dict định dạng, hoặc giá trị khác | `regular`; `italic`; `bold`; `bolditalic`; giá trị không phải dict |
| định dạng của biến thể | tham số | dict định dạng → đường dẫn | có ít nhất một trong `woff2`, `woff`, `truetype`; không có cái nào |

**Output**

Kết quả là một chuỗi gồm các khối `@font-face`, mỗi dòng cách nhau bằng xuống dòng.

| Điều kiện | Kết quả |
|---|---|
| Không có font nào hợp lệ | `""` |
| Tên font không có trong `fonts` | Bỏ qua |
| Biến thể không phải dict, hoặc không có định dạng nào trong ba định dạng | Bỏ qua |
| Mỗi biến thể hợp lệ | Một khối: `font-family: "<tên>"`; `font-style: italic` cho `italic`/`bolditalic`, `normal` cho biến thể khác; `font-weight: bold` cho `bold`/`bolditalic`, `normal` cho biến thể khác; `src:` liệt kê các định dạng có mặt theo thứ tự woff2, woff, truetype dạng `url('<static>') format('<định dạng>')`; `font-display: swap` |

---

<a id="u104"></a>

### U104 `Command.handle` (lệnh `init`)
`common/management/commands/init.py:55-128` · phương thức · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `options["interactive"]` | tham số dòng lệnh | bool | tương tác; không tương tác |
| biến môi trường `DJANGO_SUPERUSER_EMAIL` và biến tên, slug tổ chức | môi trường | str | đủ; thiếu ít nhất một (chỉ xét khi không tương tác) |
| tên, slug tổ chức | bàn phím hoặc biến môi trường | str | hợp lệ; slug không hợp lệ hoặc đã tồn tại |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tương tác và thiếu biến môi trường | In lỗi "You must provide the environment variable …"; thoát với mã -1 |
| Luôn luôn (nếu không thoát) | Tạo tài khoản quản trị qua `createsuperuser` |
| Slug hợp lệ | Tạo tổ chức và nhóm, quản trị viên vừa tạo là thành viên; in URL tạo sự kiện và URL quản lý nhóm |
| Slug không hợp lệ, chế độ tương tác | In lỗi, hỏi lại slug |
| Slug không hợp lệ, không tương tác | In lỗi; thoát với mã -1 |

**Tùy chọn**
- Toàn bộ chạy trong một transaction.
- Ghi chú: danh sách biến bắt buộc ghi `DJANGO_SUPERUSER_EMAIL` hai lần.

---

<a id="u105"></a>

### U105 `EventPluginSignal._is_active`
`common/signals.py:39-58` · phương thức tĩnh · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender` | tham số | `Event` hoặc rỗng | rỗng; sự kiện không bật plugin; sự kiện có danh sách plugin |
| module của `receiver` | tham số | str | thuộc `CORE_MODULES`; thuộc ứng dụng plugin đã đăng ký (ở cấp module bất kỳ); không thuộc ứng dụng nào |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Receiver thuộc module lõi | `True` |
| Có sự kiện nhưng không bật plugin nào | `False` |
| Có sự kiện, tìm được ứng dụng của receiver và ứng dụng nằm trong plugin của sự kiện | `True` |
| Có sự kiện, ứng dụng không trong danh sách hoặc không tìm được | Giá trị falsy |
| Không có sự kiện | `False` |

---

<a id="u106"></a>

### U106 `EventForm.__init__`
`event/interfaces/forms/event.py:191-248` · phương thức (khởi tạo) · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `is_administrator` | tham số | bool | True; False (mặc định) |
| cờ `show_featured` của sự kiện | DB | str | `never`; khác |
| tên miền riêng | DB | str | có; rỗng |
| ngôn ngữ hệ thống | cấu hình | — | hiển thị; ẩn nhưng do plugin bật; ẩn |
| phông chữ có sẵn | plugin / môi trường | list | rỗng; có |
| cờ `use_tracks` | DB | bool | xem U349 |

**Output** (cấu hình các trường của form)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Gợi ý tên miền riêng có hướng dẫn trỏ CNAME về `SITE_HOST`; gợi ý `show_featured` có liên kết trang nổi bật; gợi ý ngày kết thúc nhắc về việc dời slot |
| Luôn luôn | Giá trị đầu của `locales`, `content_locales` lấy từ sự kiện; lựa chọn `locales` gồm ngôn ngữ hiển thị hoặc do plugin bật |
| `show_featured` = `never` | Bỏ trường `featured_sessions_text` |
| Có tên miền riêng | Tiền tố hiển thị của slug = `"<tên miền>/"` |
| Không phải quản trị viên | Slug bị khóa, gợi ý "Please contact your administrator …" |
| Có phông chữ | Trường phông tiêu đề / nội dung có lựa chọn mặc định (Titillium Web / Muli) + các phông sắp theo tên |
| Không có phông | Bỏ hai trường phông |
| Luôn luôn | Cấu hình các trường đăng ký khán giả (U349) |

---

<a id="u107"></a>

### U107 `PreferencesView.post`
`orga/views/person.py:185-235` · phương thức · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| thân request | request | JSON | không phải JSON; JSON hợp lệ |
| `table_name` | JSON | str | thiếu / rỗng; có |
| `reset` | JSON | bool | True; False / thiếu |
| `columns` | JSON | list hoặc khác | thiếu / `null`; list; không phải list |
| `ordering` | JSON | list hoặc khác | thiếu / `null`; list rỗng; list khác rỗng; không phải list |

**Output**: `JsonResponse`

| Điều kiện | Kết quả |
|---|---|
| JSON không hợp lệ | 400 `{"error": "Invalid JSON"}` |
| Thiếu `table_name` | 400 `{"error": "table_name is required"}` |
| `reset` | Xóa tùy chọn cột và thứ tự của bảng; `{"success": true}` |
| `columns` không phải list | 400 `{"error": "columns must be a list"}` |
| `ordering` không phải list | 400 `{"error": "ordering must be a list"}` |
| Còn lại | Lưu `columns` nếu có; `ordering` khác rỗng thì lưu, rỗng thì xóa; `{"success": true}` |
| Lỗi `ValueError` / `KeyError` / `AttributeError` | 500 `{"error": "<thông điệp>"}` |

---

<a id="u108"></a>

### U108 `questions_for_user`
`submission/domain/queries/question.py:53-90` · hàm · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | vô danh; đăng nhập |
| quyền trong `event` | DB | — | reviewer không có quyền sửa bài (được / không được xem tên diễn giả); `update_question`; `orga_list_question`; `list_question`; không quyền nào |
| giới hạn nhóm của câu hỏi | DB | — | không giới hạn; thuộc nhóm của người dùng; nhóm khác |

**Output**: QuerySet câu hỏi (không trùng)

| Điều kiện | Kết quả |
|---|---|
| Reviewer giới hạn, được xem tên | Câu hỏi đang hoạt động hiển thị cho reviewer hoặc dành cho reviewer |
| Reviewer giới hạn, không được xem tên | Câu hỏi công khai |
| `update_question` hoặc `orga_list_question` | Mọi câu hỏi |
| `list_question` | Câu hỏi công khai |
| Không quyền nào | Rỗng |
| — Lọc nhóm | Vô danh: chỉ câu hỏi không giới hạn nhóm; đăng nhập: không giới hạn hoặc thuộc nhóm của mình |

---

<a id="u109"></a>

### U109 `_resolve_fonts`
`submission/interfaces/cards.py:165-201` · hàm · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` hoặc `None` | `None`; có |
| font tiêu đề / văn bản của sự kiện | DB | str | rỗng; không có trong danh sách font; có |
| kiểu font đăng ký được | plugin | set | có / không `regular`, `bold`, `italic` |

**Output**: `(font tiêu đề, font văn bản, font nghiêng)`

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | `("Titillium-Bold", "Muli", "Muli-Italic")` |
| Font tiêu đề hợp lệ, đăng ký được `regular` | Tiêu đề = `<tên>`, hoặc `<tên>-Bold` nếu có `bold` |
| Font văn bản hợp lệ, đăng ký được `regular` | Văn bản = `<tên>`; nghiêng = `<tên>-Italic` nếu có `italic`, không thì `<tên>` |
| Còn lại | Giữ font mặc định tương ứng |

---

<a id="u110"></a>

### U110 `QuestionOrgaForm.clean_options`
`submission/interfaces/forms/question.py:463-482` · phương thức · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tệp `options` | form | file hoặc rỗng | không có; không đọc được / không phải UTF-8; JSON list các object; JSON không phải list; JSON list có phần tử không phải object; văn bản thường |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có tệp | `None` |
| Không đọc được | `ValidationError` "Could not read file." |
| JSON list các object | List chuỗi đa ngôn ngữ |
| Còn lại | List các dòng (đã bỏ khoảng trắng, bỏ dòng rỗng) |

---

<a id="u111"></a>

### U111 `SubmissionInfoForm._prefill_initial`
`submission/interfaces/forms/submission.py:78-94` · phương thức · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `initial` | tham số | dict | có / không có `submission_type` |
| `instance` | tham số | `Submission` hoặc `None` | `None`; có (có / không có loại bài, ngôn ngữ) |
| `self.access_code` | self | mã hoặc `None` | `None`; có (có / không có loại bài, track) |

**Output**: `None`; `initial` được bổ sung

| Điều kiện | Kết quả |
|---|---|
| Không có bài hoặc bài chưa có loại | `submission_type` = loại đầu của mã, không thì giá trị sẵn có, không thì loại mặc định của CfP |
| Không có bài và có mã | `track` = track đầu của mã (có thể `None`) |
| Không có bài hoặc bài chưa có ngôn ngữ | `content_locale` = ngôn ngữ sự kiện |

---

<a id="u112"></a>

### U112 `AnswerSerializer.validate`
`api/serializers/question.py:274-297` · phương thức (validator) · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | dict | có / không có `options`; có / không có `answer_file` |
| câu hỏi | `data["question"]` hoặc câu hỏi của instance | `Question` | kiểu nhiều lựa chọn; kiểu file; kiểu khác |
| `question.min_options`, `max_options` | DB | int hoặc `None` | số lựa chọn dưới min; trong khoảng; trên max |
| `question.allowed_file_types` | DB | danh sách loại file | — |
| phần mở rộng của `answer_file` | tham số | str | thuộc danh sách cho phép (so sánh chữ thường); không thuộc |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi nhiều lựa chọn, có `options`, số lựa chọn ngoài [min, max] | `ValidationError` gắn ở trường `options` |
| Câu hỏi kiểu file, có `answer_file`, phần mở rộng không được phép | `ValidationError` ở `answer_file`: "This file type is not allowed for this question, it has to be one of: …" |
| Còn lại | Trả về `data` |

---

<a id="u113"></a>

### U113 `SubmissionSerializer.get_resources`
`api/serializers/submission.py:279-289` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj.resources` | DB | list `Resource` | rỗng; có tài nguyên có URL; tài nguyên không có URL; công khai; nội bộ |
| `resource.link` | DB | str hoặc rỗng | dùng để sắp xếp |
| `context["public_resources"]` | self (context) | bool, mặc định True | True; False |
| tham số `expand` có `resources` | request | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tài nguyên không có URL | Luôn bị loại |
| `public_resources` = True | Chỉ giữ tài nguyên công khai |
| Luôn luôn | Sắp tăng dần theo `link` (rỗng coi là `""`, đứng đầu) |
| Không mở rộng `resources` | Danh sách pk |
| Có mở rộng `resources` | Dữ liệu serialize |

---

<a id="u114"></a>

### U114 `generic_event_prefetch`
`common/domain/queries/log.py:14-45` · hàm · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các model đã đăng ký | môi trường | danh sách model Django | model có khóa ngoại tên `event` / `submission` / `question` trỏ đúng tới `Event` / `Submission` / `Question`; model không có; model có khóa ngoại `user` trỏ tới `User` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Một `GenericPrefetch("content_object", …)` gồm một queryset cho mỗi model có ít nhất một khóa ngoại đủ điều kiện |
| Model có khóa `event` / `submission` / `question` | Queryset của model nạp kèm cấu hình CfP qua khóa đó |
| Model đủ điều kiện có thêm khóa `user` | Queryset nạp kèm người dùng |
| Model không có khóa đủ điều kiện | Không có trong kết quả, kể cả khi có khóa `user` |

**Tùy chọn**
- Tác dụng phụ: nạp trước content type của các model đủ điều kiện vào cache.

---

<a id="u115"></a>

### U115 `EnhancedSelectMixin.create_option`
`common/forms/widgets.py:311-328` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | giá trị lựa chọn | rỗng; có `instance` (đối tượng model); không có `instance` |
| `self.description_field` | self | tên thuộc tính hoặc rỗng | rỗng; có (giá trị trên đối tượng rỗng / khác rỗng) |
| `self.color_field` | self | tên thuộc tính, hàm, hoặc rỗng | rỗng; tên thuộc tính (giá trị rỗng / khác rỗng); hàm |

**Output** (dict lựa chọn của widget)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lựa chọn chuẩn của Django |
| Có `instance`, có trường mô tả và giá trị khác rỗng | Thêm `data-description` |
| Có `instance`, có trường màu và giá trị khác rỗng | Thêm `data-color` |
| Không có `instance` và `color_field` là hàm | Thêm `data-color` = kết quả gọi hàm với `value` |
| Các trường hợp khác | Không thêm thuộc tính |

---

<a id="u116"></a>

### U116 `settings_snapshot`
`common/log.py:152-174` · hàm · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | đối tượng model | — |
| dữ liệu nhật ký của `obj` | DB | dict | — |
| `forms` | tham số | các lớp form | sinh danh sách khóa `đường_dẫn.tên` (U231) |
| mỗi `đường_dẫn` | — | — | là một cột JSON trong dữ liệu của `obj`; không phải (đọc qua thuộc tính, ví dụ `settings`) |
| mỗi `tên` trong cột JSON | DB | — | có giá trị; không có (dùng giá trị mặc định của trường) |

**Output**: dict dữ liệu của `obj` sau khi bổ sung

| Điều kiện | Kết quả |
|---|---|
| Đường dẫn là cột JSON và có khóa `tên` | `data["<đường_dẫn>.<tên>"]` = giá trị trong cột |
| Đường dẫn là cột JSON, không có khóa | `data["<đường_dẫn>.<tên>"]` = giá trị mặc định của khóa đó |
| Đường dẫn không phải cột JSON | `data["<đường_dẫn>.<tên>"]` = giá trị thuộc tính, đã chuyển sang dạng ghi được vào nhật ký |
| Luôn luôn | Mỗi cột JSON đã được tách khóa thì loại các khóa đó khỏi cột (không ghi trùng) |

---

<a id="u117"></a>

### U117 `EventMiddleware._select_locale`
`common/middleware/event.py:269-294` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.event` | request | `Event` hoặc rỗng | có (dùng ngôn ngữ và múi giờ của sự kiện); không |
| ngôn ngữ theo tham số `lang`, người dùng, cookie, trình duyệt, sự kiện | request / DB | str hoặc rỗng | mỗi nguồn có / không có ngôn ngữ hợp lệ |
| `LANGUAGE_CODE`, `LANGUAGES_INFORMATION`, `TIME_ZONE` | cấu hình | — | — |
| người dùng | request | `User` | đã đăng nhập; ẩn danh |
| tên múi giờ | DB / cấu hình | str | hợp lệ; không tồn tại |

**Output** (tác dụng lên request)

| Điều kiện | Kết quả |
|---|---|
| Có sự kiện | Ngôn ngữ hỗ trợ = ngôn ngữ của sự kiện; ngược lại = mọi ngôn ngữ hệ thống |
| Luôn luôn | Kích hoạt ngôn ngữ của nguồn đầu tiên có kết quả theo thứ tự: `lang` → người dùng → cookie → trình duyệt → sự kiện → `LANGUAGE_CODE`; `request.LANGUAGE_CODE` = ngôn ngữ đang kích hoạt |
| Có sự kiện | Múi giờ = múi giờ sự kiện |
| Không có sự kiện, người dùng đã đăng nhập | Múi giờ = múi giờ người dùng |
| Còn lại | Múi giờ = `TIME_ZONE` |
| Múi giờ hợp lệ | Kích hoạt múi giờ; `request.timezone` = tên múi giờ |
| Múi giờ không tồn tại | Bỏ qua lỗi; không đặt `request.timezone`, giữ múi giờ đang kích hoạt |

---

<a id="u118"></a>

### U118 `RejectInvalidInputMiddleware.process_request`
`common/middleware/security.py:31-52` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| đường dẫn | request | str | có / không có `\x00` |
| chuỗi truy vấn | request | str | có `\x00`; có `%00`; sạch |
| phương thức | request | str | `POST`; khác |
| content type | request | str | `application/x-www-form-urlencoded`; khác (ví dụ multipart) |
| khóa và giá trị POST | request | str | có / không có `\x00` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đường dẫn có `\x00`, hoặc truy vấn có `\x00` / `%00` | `BadRequest("Invalid characters in input.")` |
| POST form-urlencoded có khóa hoặc giá trị chứa `\x00` | `BadRequest("Invalid characters in input.")` |
| Còn lại (kể cả multipart có `\x00`) | `None`, request đi tiếp |

---

<a id="u119"></a>

### U119 `form_errors`
`common/templatetags/form_errors.py:27-52` · hàm (tag template) · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `*forms` | tham số | form, formset, hoặc list lồng nhau | đã hiển thị tóm tắt / chưa; formset; form thường |
| lỗi của mỗi form | tham số | — | lỗi chung; lỗi trường ẩn; lỗi trường thường |
| `fields` | tham số | bool | True; False |

**Output**: dict `{errors, field_errors}`

| Điều kiện | Kết quả |
|---|---|
| Form đã hiển thị tóm tắt | Bỏ qua |
| Luôn luôn | Mỗi form còn lại được đánh dấu đã hiển thị |
| Formset | `errors` nhận lỗi chung của formset |
| Form thường | `errors` nhận lỗi chung và lỗi các trường ẩn |
| `fields` = True | `field_errors` = các trường có lỗi của mọi form còn lại |
| `fields` = False | `field_errors` = `[]` |

---

<a id="u120"></a>

### U120 `Event.clean`
`event/models/event.py:465-481` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `slug` | self | str | rỗng; có chữ hoa; trùng sự kiện khác; duy nhất |
| `date_from`, `date_to` | self | `date` hoặc rỗng | thiếu một; `from` ≤ `to`; `from` > `to` |
| `locale`, `locales` | self | str, list | thiếu; `locale` thuộc `locales`; không thuộc |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có slug | Slug chuyển thành chữ thường |
| Slug trùng sự kiện khác | Lỗi kiểm tra slug |
| `date_from` > `date_to` | `ValidationError` ở `date_from` |
| `locale` không thuộc `locales` | `ValidationError` ở `locale` "Your default language needs to be one of your active languages." |
| Còn lại | Không lỗi |

---

<a id="u121"></a>

### U121 `filter_recipients`
`mail/domain/smtp.py:79-99` · hàm · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `to` | tham số | str hoặc list | chuỗi; list có phần tử rỗng; địa chỉ thuộc tên miền debug (`localhost`, `example.org`, `example.com`); địa chỉ thường |
| `DEBUG` | cấu hình | bool | True; False |
| backend mặc định | cấu hình | str | `locmem` (test); khác |

**Output**: list địa chỉ

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Chuỗi đổi thành list 1 phần tử; bỏ phần tử rỗng |
| Không `DEBUG` và backend không phải `locmem` | Bỏ địa chỉ kết thúc bằng tên miền debug |
| Còn lại | Giữ mọi địa chỉ khác rỗng |

---

<a id="u122"></a>

### U122 `serialize_slot`
`orga/views/schedule.py:243-277` · hàm · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `slot` | tham số | `TalkSlot` | không có bài (giờ nghỉ); có bài |
| bài | DB | `Submission` | có / không có track; có / không có thời lượng |
| phòng, giờ bắt đầu / kết thúc | DB | — | có; rỗng |
| `warnings` | tham số | list hoặc `None` | — |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Không có bài | Dữ liệu giờ nghỉ của slot |
| Có bài | Dữ liệu giờ nghỉ, ghi đè / bổ sung: `id`, `title`, `speakers` (tên theo thứ tự), `submission_type`, `track` (`{name, color}` hoặc `None`), `state`, `description`, `abstract`, `notes`, `duration` (của bài, không có thì mặc định của loại bài), `content_locale`, `do_not_record`, `room` (id hoặc `None`), `start`/`end` (ISO theo giờ địa phương hoặc `None`), `url`, `warnings` (hoặc `[]`) |

---

<a id="u123"></a>

### U123 `QuestionAnswerFilter.filter`
`submission/interfaces/filters.py:120-136` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `qs` | tham số | QuerySet | — |
| `value` | tham số | list | giá trị cụ thể; `ANSWERED`; `UNANSWERED`; kết hợp |
| câu hỏi có lựa chọn | self | bool | True; False |

**Output**: QuerySet (hợp các điều kiện)

| Điều kiện | Kết quả |
|---|---|
| Giá trị cụ thể, câu hỏi có lựa chọn | Đối tượng có câu trả lời chọn một trong các lựa chọn |
| Giá trị cụ thể, câu hỏi tự do | Đối tượng có câu trả lời đúng bằng một trong các giá trị |
| `ANSWERED` | Đối tượng có câu trả lời có lựa chọn hoặc nội dung khác rỗng |
| `UNANSWERED` | Đối tượng không có câu trả lời |
| `value` rỗng | Không lọc điều kiện nào thêm |

---

<a id="u124"></a>

### U124 `QuestionOrgaForm._get_pending_option_count`
`submission/interfaces/forms/question.py:484-496` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu hỏi đã lưu | self | bool | có (đếm lựa chọn hiện có); chưa (0) |
| tệp lựa chọn tải lên | form | list | không có; có |
| `options_replace` | form | bool | True; False |
| formset lựa chọn | self | formset hoặc `None` | không có; không hợp lệ; hợp lệ (dòng có / không có nội dung, có / không đánh dấu xóa) |

**Output**: int

| Điều kiện | Kết quả |
|---|---|
| Có tải lên, thay thế | Số lựa chọn tải lên |
| Có tải lên, không thay thế | Số hiện có + số tải lên |
| Formset không có hoặc không hợp lệ | Số hiện có |
| Còn lại | Số dòng formset có nội dung và không bị xóa |

---

<a id="u125"></a>

### U125 `ReviewScoreCategoryForm.save`
`submission/interfaces/forms/review.py:221-239` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| điểm hiện có | form | list | trường liên quan có / không thay đổi; giá trị rỗng / có |
| điểm mới | form | list | có / không có giá trị; có / không có nhãn |

**Output**: hạng mục đã lưu

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lưu hạng mục |
| Điểm hiện có thay đổi, giá trị rỗng | Xóa điểm |
| Điểm hiện có thay đổi, có giá trị | Cập nhật giá trị và nhãn |
| Điểm hiện có không đổi | Giữ nguyên |
| Điểm mới có giá trị và nhãn | Tạo điểm |
| Điểm mới thiếu giá trị hoặc nhãn | Không tạo |

---

<a id="u126"></a>

### U126 `SpeakerSerializer.get_answers`
`api/serializers/speaker.py:66-79` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | hồ sơ diễn giả | có các câu trả lời đã nạp sẵn |
| `context["questions"]` | self (context) | list `Question` | không có / rỗng; có câu hỏi dành cho diễn giả; chỉ có câu hỏi dành cho đối tượng khác |
| tham số `expand` có `answers` | request | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có câu hỏi trong context | `[]` |
| Không mở rộng `answers` | Danh sách pk các câu trả lời của diễn giả cho câu hỏi dành cho diễn giả (có trong context), sắp theo vị trí câu hỏi |
| Có mở rộng `answers` | Dữ liệu serialize đầy đủ của cùng tập câu trả lời đó, cùng thứ tự |

---

<a id="u127"></a>

### U127 `SubmissionViewSet.get_queryset`
`api/views/submission.py:258-295` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không |
| tham số `expand` | request | — | có / không có `speakers`, `answers`, `speakers.answers` |
| `self.can_change_submissions` | self | bool | có quyền sửa bài; không |
| `cfp.request_availabilities` | cấu hình | bool | True; False |
| cờ `attendee_signup` | cấu hình | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | Queryset mặc định của view |
| Có sự kiện | Queryset các bài người dùng được xem, sắp theo mã bài |
| Bật cờ `attendee_signup` | Mỗi bài có thêm thông tin trạng thái đăng ký khán giả |
| Có quyền sửa bài | Nạp kèm review, người review được gán, lời mời |
| Mở rộng `speakers`, có quyền sửa bài, CfP thu thập lịch rảnh | Nạp kèm lịch rảnh của diễn giả |

---

<a id="u128"></a>

### U128 `CfPFlow.__init__`
`cfp/flow/flow.py:45-65` · phương thức (khởi tạo) · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `event.cfp.settings["flow"]` | cấu hình | dict | cấu hình tùy biến các bước |
| bước do plugin đăng ký | tín hiệu `cfp_steps` | danh sách lớp bước, hoặc exception | không có plugin; plugin trả lớp bước; plugin lỗi |

**Output** (trạng thái của đối tượng)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `self.config` là cấu hình đã chuẩn hóa. `steps_dict` chứa các bước mặc định cùng bước của plugin, sắp tăng theo độ ưu tiên, khóa là định danh bước |
| Luôn luôn | Các bước được nối thành chuỗi: mỗi bước biết bước trước và bước sau; bước đầu không có bước trước, bước cuối không có bước sau |
| Plugin trả về exception | Ghi cảnh báo, bỏ qua plugin đó, không ném lỗi |
| Hai bước trùng định danh | Bước đứng sau (ưu tiên lớn hơn) ghi đè trong `steps_dict` |

---

<a id="u129"></a>

### U129 `CfPFlow.update_field_config`
`cfp/flow/flow.py:149-168` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `step_id` | tham số | str | bước đã có trong cấu hình; bước chưa có |
| `field_key` | tham số | str | trường đã có cấu hình trong bước; chưa có |
| `label` | tham số | str hoặc `None` | rỗng; có giá trị |
| `help_text` | tham số | str hoặc `None` | rỗng; có giá trị |
| `self.config` | self | dict cấu hình flow | — |

**Output** (cấu hình được lưu lại)

| Điều kiện | Kết quả |
|---|---|
| Bước chưa có trong cấu hình | Tạo cấu hình rỗng cho bước đó trước khi xử lý |
| Trường đã có cấu hình | Ghi `label` nếu `label` khác rỗng; ghi `help_text` nếu `help_text` khác rỗng; giá trị rỗng giữ nguyên giá trị cũ |
| Trường chưa có cấu hình | Thêm vào cuối danh sách trường của bước một mục `{"key": field_key}`, kèm `label` / `help_text` nếu khác rỗng |
| Luôn luôn | Cấu hình mới được lưu vào cài đặt CfP của sự kiện |

**Tùy chọn**
- Ghi chú: hàm chỉ sao chép nông cấu hình, nên các dict lồng bên trong của `self.config` cũng bị sửa theo.

---

<a id="u130"></a>

### U130 `LocaleSet.get`
`cfp/views/locale.py:17-42` · phương thức (view) · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `?locale=` | request (GET) | str | thuộc danh sách ngôn ngữ hệ thống; không thuộc; không có |
| `?next=` | request (GET) | str | URL hợp lệ để quay lại; không có |
| `request.user` | request | `User` | đã đăng nhập; vô danh |
| hồ sơ diễn giả ở sự kiện hiện tại | DB | `SpeakerProfile` hoặc không có | có; không có; request không gắn sự kiện |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Chuyển hướng tới URL `next` (đã bỏ tham số `locale`), mặc định `/` |
| `locale` không hợp lệ hoặc không có | Không lưu gì, không đặt cookie |
| `locale` hợp lệ | Đặt cookie ngôn ngữ = `locale`, thời hạn 10 năm |
| `locale` hợp lệ, người dùng đã đăng nhập | Lưu `locale` vào tài khoản |
| `locale` hợp lệ, đã đăng nhập, có hồ sơ diễn giả ở sự kiện | Lưu thêm `locale` vào hồ sơ diễn giả |

---

<a id="u131"></a>

### U131 `parse_attributes`
`common/components.py:91-113` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `token` | tham số | token template `{% tên a=b c=d %}` | không có thuộc tính; các phần tử dạng `tên=giá_trị` |
| mỗi phần tử thuộc tính | tham số | str | đúng dạng `tên=giá_trị`; thiếu `=`; có `=` nhưng giá trị rỗng |
| `props` | tham số | tập tên thuộc tính cho phép | tên thuộc / không thuộc `props` |
| `slots` | tham số | tập tên slot, mặc định rỗng | rỗng; có |
| `parser` | tham số | parser template | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có thuộc tính | `{}` |
| Một phần tử không đúng dạng `tên=giá_trị` (thiếu `=` hoặc giá trị rỗng) | `TemplateSyntaxError` "{% tên %} takes attribute=value pairs, but got '…'." |
| Tên không thuộc `props` | `TemplateSyntaxError` "… got an unknown attribute '…'. Accepted attributes: <danh sách hoặc none>." kèm " Slots: …." nếu có slot |
| Một tên xuất hiện hai lần | `TemplateSyntaxError` "… got the attribute '…' twice." |
| Mọi thuộc tính hợp lệ | Dict tên → biểu thức template đã biên dịch từ giá trị |

---

<a id="u132"></a>

### U132 `get_language_from_query`
`common/middleware/locale.py:22-38` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `lang` | request (query) | str | không có / rỗng; có trong `supported` (không phân biệt hoa thường); mã hợp lệ theo `validate_language`; cùng tiền tố với một mã hỗ trợ (ví dụ `de-at` khi hỗ trợ `de`); không khớp |
| `supported` | tham số | list mã ngôn ngữ | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có `lang` | `None` |
| `lang` (chữ thường) có trong `supported` | Trả mã đó; ghi vào `request.COOKIES` dưới tên cookie ngôn ngữ |
| `validate_language` trả mã | Trả mã đó; ghi cookie |
| Có mã hỗ trợ bằng tiền tố hoặc bắt đầu bằng `<tiền tố>-` | Trả mã đầu tiên như vậy; ghi cookie |
| Không khớp | `None`, không ghi cookie |

---

<a id="u133"></a>

### U133 `_remap_filter`
`common/receivers.py:65-83` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `param` | tham số | str | `track`; `submission_type`; `tags`; bắt đầu tiền tố câu hỏi; khác |
| `values` | tham số | list | — |
| các bảng ánh xạ id cũ → id mới | tham số | dict | câu hỏi có / không ánh xạ được; câu hỏi có / không có bảng lựa chọn |

**Output**: cặp `(tham số mới, giá trị mới)`; giá trị luôn được đổi sang chuỗi

| Điều kiện | Kết quả |
|---|---|
| `track` / `submission_type` / `tags` | Giữ tên tham số; giá trị được ánh xạ theo bảng tương ứng |
| Tham số câu hỏi không ánh xạ được | `(None, [])` |
| Câu hỏi ánh xạ được, không có bảng lựa chọn | Tham số mới; giữ giá trị |
| Câu hỏi ánh xạ được, có bảng lựa chọn | Tham số mới; giá trị lựa chọn được ánh xạ |
| Tham số khác | Giữ nguyên tham số và giá trị |

---

<a id="u134"></a>

### U134 `EventPluginSignal.send`
`common/signals.py:60-89` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender` | tham số | `Event`, rỗng, hoặc kiểu khác | — |
| các receiver đã kết nối | self | list | rỗng; sender đã ghi nhận là không có receiver; có |
| trạng thái hoạt động của mỗi receiver | — | bool | theo U105 |
| `**named` | tham số | dict | truyền cho receiver |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `sender` khác rỗng và không phải `Event` | `ValueError("Sender needs to be an event.")` |
| Không có receiver | `[]` |
| Còn lại | List `(receiver, phản hồi)` của các receiver đang hoạt động, sắp theo tên module rồi tên hàm |

---

<a id="u135"></a>

### U135 `CSVSerializer.format_value`
`common/tables/export.py:136-148` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | `None`; bool; list / tuple / set; `datetime`; `date` / `time`; kiểu khác |
| `self.options["list_delimiter"]` | self | str | khóa có trong bảng dấu phân cách; không có (mặc định xuống dòng) |

**Output**: `str`

| Điều kiện | Kết quả |
|---|---|
| `None` | `""` |
| bool | `"Yes"` / `"No"` (đã dịch) |
| list / tuple / set | Các phần tử định dạng đệ quy, nối bằng dấu phân cách |
| `datetime` | Chuỗi ISO theo múi giờ sự kiện |
| `date` / `time` | Chuỗi ISO |
| Còn lại | `str(value)` |

---

<a id="u136"></a>

### U136 `QuestionColumnMixin._load_all_answers`
`common/tables/table.py:77-105` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các dòng của bảng | self | list | rỗng; có |
| các cột câu hỏi | self | list | không có; có |
| câu trả lời | DB | `Answer` | thuộc dòng và câu hỏi của bảng / không |

**Output** (`self._answers_cache`)

| Điều kiện | Kết quả |
|---|---|
| Không có dòng | `{}` |
| Còn lại | Dict 2 tầng: id đối tượng của dòng → (id câu hỏi → câu trả lời); chỉ gồm câu trả lời của các dòng hiện có cho các câu hỏi có cột |

---

<a id="u137"></a>

### U137 `PretalxTable.has_event_permission`
`common/tables/table.py:163-171` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `permission` | tham số | str hoặc rỗng | rỗng; tên đầy đủ có `.`; tên ngắn |
| `self.event` | self | `Event` hoặc rỗng | — |
| `self.user` | self | `User` hoặc rỗng | rỗng; chưa lưu (không `pk`); có |
| `Meta.model` | self | lớp model | không có; không có `get_perm`; có |
| quyền của người dùng | DB | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thiếu quyền, sự kiện, người dùng, hoặc người dùng không có `pk` | `False` |
| Tên ngắn và model không có / không có `get_perm` | `False` |
| Còn lại | `True` nếu người dùng có quyền (tên đầy đủ, hoặc tên ngắn đổi qua model) trên sự kiện; ngược lại `False` |

---

<a id="u138"></a>

### U138 `PretalxTable.as_values`
`common/tables/table.py:249-258` · phương thức (generator) · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `exclude_columns` | tham số | iterable tên cột hoặc `None` | `None`; có tên cột trong bảng; có tên không tồn tại |
| cột xuất | self | list | theo U233 |
| các dòng | self | list | rỗng; có; bản ghi có / không có `code` |

**Output**: generator các list

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Phần tử đầu: `["ID", tiêu đề các cột xuất không bị loại]` |
| Mỗi dòng | `[mã định danh, giá trị từng ô của các cột trên]` |
| Bản ghi có `code` khác rỗng | Mã định danh = `code` |
| Bản ghi không có `code` | Mã định danh = `pk` |
| Không có dòng | Chỉ có dòng tiêu đề |

---

<a id="u139"></a>

### U139 `CRUDView.get_url_pattern`
`common/views/generic.py:628-640` · phương thức lớp · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `url_base` | tham số | str | — |
| `action` | tham số | str | `list`; `create`; `detail`; `update`; `delete`; khác |
| `detail_is_update`, `path_converter`, `lookup_field` | lớp | — | `detail_is_update` True / False |

**Output** (`<k>` = `<path_converter:lookup_field>`)

| Điều kiện | Kết quả |
|---|---|
| `list` | `"<base>/"` |
| `create` | `"<base>/new/"` |
| `detail`, hoặc `update` khi `detail_is_update` | `"<base>/<k>/"` |
| `update` | `"<base>/<k>/edit/"` |
| `delete` | `"<base>/<k>/delete/"` |
| Khác | `None` |

---

<a id="u140"></a>

### U140 `post_create_event`
`event/domain/event.py:53-84` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | có / không có logo |
| `user` | tham số | `User` | có / không có nhóm của tổ chức với quyền tất cả sự kiện + sửa cài đặt + sửa bài |
| `deadline` | tham số | `datetime` hoặc `None` | — |
| `display_settings` | tham số | dict hoặc rỗng | rỗng; mọi giá trị rỗng; có giá trị khác rỗng |

**Output** (thay đổi DB, trong transaction)

| Điều kiện | Kết quả |
|---|---|
| Có `deadline` | Hạn CfP = `deadline` theo múi giờ sự kiện |
| Có giá trị hiển thị khác rỗng | Ghi các khóa đó vào cài đặt hiển thị và lưu |
| Có logo | Xử lý ảnh logo |
| Người dùng chưa có quyền đầy đủ | Tạo nhóm "Team <tên sự kiện>" (sửa cài đặt, sửa bài), thêm người dùng, giới hạn nhóm ở sự kiện này |
| Đã có quyền | Không tạo nhóm |

---

<a id="u141"></a>

### U141 `EventWizardPluginForm.__init__`
`event/interfaces/forms/event.py:701-735` · phương thức (khởi tạo) · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| plugin đã cài theo nhóm | môi trường | dict nhóm → list plugin | rỗng; có |
| `copy_from_event` | tham số | `Event` hoặc `None` | `None`; có (plugin còn / không còn cài) |

**Output** (trường của form)

| Điều kiện | Kết quả |
|---|---|
| Không có plugin | Form không có trường `plugins` |
| Có plugin | Trường `plugins` (không bắt buộc) với lựa chọn nhóm theo danh mục |
| Có sự kiện nguồn | Giá trị đầu = plugin của sự kiện nguồn còn được cài |
| Không có | Giá trị đầu rỗng |

---

<a id="u142"></a>

### U142 `get_used_placeholders`
`mail/domain/placeholders.py:372-384` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | bất kỳ | rỗng; chuỗi (có / không có `{tên}`); đối tượng có `data` (ví dụ chuỗi đa ngôn ngữ); dict ngôn ngữ → chuỗi; kiểu khác |

**Output**: tập tên placeholder

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `set()` |
| Chuỗi | Tên trong các cặp `{…}` (bỏ `{}` rỗng) |
| Đối tượng có `data` khác rỗng | Kết quả của `data` |
| Dict | Hợp kết quả của mọi giá trị |
| Còn lại | `set()` |

---

<a id="u143"></a>

### U143 `CfPEditorMixin._get_ordered_field_keys`
`orga/views/cfp.py:961-973` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `fields_config` | tham số | list dict | rỗng; có (mục có / không có `key`) |
| `step_fields` | tham số | iterable khóa | — |
| `always_required` | tham số | tập hoặc `None` | — |

**Output**: list khóa

| Điều kiện | Kết quả |
|---|---|
| `fields_config` rỗng | Các khóa của `step_fields` theo thứ tự |
| Có cấu hình | Khóa theo thứ tự cấu hình (bỏ mục không có `key`) |
| — Khóa của bước chưa có trong cấu hình, thuộc `always_required` | Chèn lên đầu |
| — Khóa chưa có, không bắt buộc | Thêm vào cuối |

---

<a id="u144"></a>

### U144 `TalkUpdate.patch`
`orga/views/schedule.py:385-415` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start` | JSON | str ISO hoặc thiếu | thiếu; có |
| `room` | JSON | id hoặc thiếu | thiếu (dùng phòng hiện tại); phòng hiển thị; phòng không hợp lệ |
| `end`, `duration` | JSON | — | thiếu; có |
| `title` | JSON | str | rỗng; có |
| slot | DB | `TalkSlot` | có bài; giờ nghỉ |
| yêu cầu lịch rảnh của CfP | DB | bool | — |

**Output**: `JsonResponse`

| Điều kiện | Kết quả |
|---|---|
| Có `start`, không có phòng hợp lệ | 400 `{"error": "Room unavailable."}` |
| Có `start` | Dời slot tới giờ / phòng mới |
| — Giờ nghỉ có `title` khác rỗng | Cập nhật mô tả |
| Không có `start` | Gỡ slot khỏi lịch |
| Luôn luôn (khi không lỗi) | Đưa tác vụ cập nhật thay đổi lịch vào hàng đợi; trả dữ liệu slot (U122) kèm cảnh báo (có xét lịch rảnh diễn giả nếu CfP yêu cầu) |

---

<a id="u145"></a>

### U145 `_signup_capacity_warnings`
`schedule/domain/warnings.py:138-168` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tính năng `attendee_signup` | DB | bool | tắt; bật |
| phòng / sức chứa phòng | DB | — | không có phòng; sức chứa rỗng / 0; có |
| bài yêu cầu đăng ký (annotate hoặc tính) | DB | bool | True; False |
| sức chứa đăng ký của bài | DB | int hoặc `None` | `None`; ≤ sức chứa phòng; > sức chứa phòng |

**Output**: list

| Điều kiện | Kết quả |
|---|---|
| Tính năng tắt, không có phòng, hoặc phòng không có sức chứa | `[]` |
| Bài không yêu cầu đăng ký | `[]` |
| Sức chứa đăng ký `None` hoặc ≤ sức chứa phòng | `[]` |
| Còn lại | `[{type: "signup_room_too_small", message: "Room "<tên>" has less space (<phòng>) than the session’s signup capacity (<bài>).", url}]` |

---

<a id="u146"></a>

### U146 `reorder_speakers`
`submission/domain/submission.py:526-550` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | — |
| `role_ids` | tham số | list str | rỗng; mọi id thuộc bài; có id không thuộc bài; cùng thứ tự cũ; khác thứ tự |
| `person`, `orga` | tham số | — | — |

**Output**: `None`

| Điều kiện | Kết quả |
|---|---|
| Có id không thuộc bài | `ValueError` "Unknown speaker role: '<id>'" |
| Còn lại | Vị trí mỗi vai trò = chỉ số trong `role_ids`; lưu vị trí |
| — Thứ tự tên diễn giả đổi | Ghi nhật ký `pretalx.submission.speakers.reorder` với thứ tự cũ và mới |
| — Không đổi | Không ghi nhật ký |

---

<a id="u147"></a>

### U147 `get_option_count_help_text`
`submission/validators/question.py:11-28` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | str | rỗng; có |
| `min_number`, `max_number` | tham số | int hoặc `None` | `None` / 0; ≥ 1; min = max; min ≠ max |

**Output**: str (đã strip)

| Điều kiện | Kết quả |
|---|---|
| Không có min lẫn max | `text` nguyên vẹn |
| Có cả hai, bằng nhau | "<text> Please select exactly <n> options." |
| Có cả hai, khác nhau | "<text> Please select between <min> and <max> options." |
| Chỉ min | "<text> Please select at least <min> options." |
| Chỉ max | "<text> Please select at most <max> options." |

---

<a id="u148"></a>

### U148 `SpeakerView.get_context_data`
`agenda/views/speaker.py:72-98` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu trả lời công khai của diễn giả | DB | list `Answer` | rỗng; có câu trả lời |
| `answer.question.variant` | DB | enum | thuộc nhóm trả lời ngắn; nhóm khác |
| `answer.question.show_icon` | DB | bool | True; False |
| `self.speaker.avatar_url` | DB | str | rỗng; có ảnh |
| `event.cfp.request_avatar` | cấu hình | bool | True; False |
| `request.user` | request | `User` | — |

**Output** (các khóa thêm vào dict ngữ cảnh)

| Điều kiện | Kết quả |
|---|---|
| Câu trả lời thuộc nhóm ngắn và câu hỏi bật biểu tượng | Vào `icon_answers` |
| Câu trả lời thuộc nhóm ngắn, không bật biểu tượng | Vào `short_answers` |
| Câu trả lời thuộc nhóm khác | Vào `long_answers` |
| Có ảnh và CfP bật ảnh đại diện | `show_avatar` truthy, ngược lại falsy |
| `show_avatar` truthy, hoặc có `short_answers`, hoặc có `icon_answers` | `show_sidebar` truthy, ngược lại falsy |
| Luôn luôn | `signed_up_codes` = mã các bài mà người dùng đã đăng ký tham dự |

---

<a id="u149"></a>

### U149 `CfPFormMixin._update_cfp_texts`
`cfp/forms.py:77-90` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `field_name` | tham số | str | trường có trong form; không có |
| `self.field_configuration` | self | dict tên trường → cấu hình, hoặc rỗng | rỗng; có nhưng không có mục cho trường; có mục cho trường |
| `help_text` trong cấu hình | cấu hình | str | rỗng; có giá trị |
| `label` trong cấu hình | cấu hình | str | rỗng; có giá trị |
| `field.added_help_text` | self | str | không có; có (ví dụ câu giới hạn độ dài) |

**Output** (thuộc tính của trường)

| Điều kiện | Kết quả |
|---|---|
| Trường không có trong form, hoặc không có cấu hình | Không thay đổi gì |
| Cấu hình không có `help_text` | `original_help_text` = `""`; `help_text` giữ nguyên |
| Cấu hình có `help_text` | `original_help_text` = help text cấu hình; `help_text` = help text cấu hình + " " + `added_help_text`, dạng rich text |
| Cấu hình có `label` khác rỗng | `label` của trường được thay bằng nhãn cấu hình |

---

<a id="u150"></a>

### U150 `PretalxCeleryExceptionReporter.get_extra_intro`
`common/exceptions.py:89-99` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.celery_args` | self | bộ giá trị hoặc rỗng | rỗng; không đủ hai phần tử; đúng hai phần tử (`args`, `kwargs`) |
| `args` | self | iterable hoặc giá trị đơn | rỗng; có phần tử |
| `kwargs` | self | dict | rỗng; có khóa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `celery_args` rỗng hoặc không đúng hai phần tử | `""` |
| `args` khác rỗng | Thêm dòng `"\nTask args: <các phần tử nối bằng ', '>"` |
| `kwargs` khác rỗng | Thêm dòng `"\nTask kwargs: <kwargs>"` |
| Cả hai rỗng | `""` |

**Tùy chọn**
- Ghi chú: `args` là chuỗi sẽ bị nối từng ký tự; `args` chứa phần tử không phải chuỗi gây `TypeError`.

---

<a id="u151"></a>

### U151 `JsonSubfieldMixin.__init__`
`common/forms/mixins.py:42-56` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số (từ khóa) | đối tượng model hoặc không có | có; không |
| `self.instance` | self | đối tượng hoặc rỗng | đã có; chưa có |
| `self.obj` | self | đối tượng hoặc không có | có; không |
| `Meta.json_fields` | self | dict tên trường → tên trường JSON | — |
| dữ liệu trong trường JSON | DB | dict hoặc rỗng | có khóa của trường con; không có |

**Output** (trạng thái của form)

| Điều kiện | Kết quả |
|---|---|
| Form chưa có `instance` và có `obj` | `instance` = `obj` |
| Form chưa có `instance`, không có `obj`, có `self.obj` | `instance` = `self.obj` |
| Dữ liệu JSON có khóa của trường con | Giá trị khởi tạo của trường con = giá trị trong JSON |
| Không có khóa | Giá trị khởi tạo = giá trị mặc định của trường JSON trên model (theo khóa đó) |

---

<a id="u152"></a>

### U152 `FunctionOrderMixin.__init__`
`common/tables/columns.py:62-85` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `order_by` | tham số | dict, list/tuple, một phần tử, hoặc rỗng | rỗng / `None`; dict; một chuỗi; một biểu thức; list gồm chuỗi và biểu thức (có thể bọc một hay nhiều lớp `Transform`) |

**Output** (trạng thái cột)

| Điều kiện | Kết quả |
|---|---|
| `order_by` rỗng | `order_function_lookup` = `{}`; lớp cha nhận `order_by` như cũ |
| Dict | `order_function_lookup` = bản sao dict; lớp cha nhận danh sách khóa |
| Một phần tử không phải list/tuple | Được bọc thành tuple rồi xử lý như danh sách |
| Phần tử là chuỗi | Giữ nguyên trong danh sách |
| Phần tử là biểu thức | Lấy tên trường gốc (bỏ qua các lớp `Transform`); `order_function_lookup[tên]` = biểu thức; danh sách nhận tên trường |

---

<a id="u153"></a>

### U153 `TemplateColumn.render`
`common/tables/columns.py:174-216` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record`, `value` | tham số | bản ghi, giá trị ô | — |
| `table.context` | tham số | dict, `Context`, hoặc rỗng | rỗng; dict; `Context` |
| `bound_column`, `bound_row` | tham số | cột, dòng | — |
| `self.template_context` | self | dict | rỗng; giá trị là hàm; giá trị thường |
| `self.extra_context` | self | dict | — |
| `self.template_code` / `self.template_name` | self | str | có mã template; chỉ có tên template |
| kết quả render | — | str | chỉ có khoảng trắng; có nội dung |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Template được render với ngữ cảnh gồm: `table`, các khóa của `template_context` (hàm thì gọi với `(record, table)`), bản ghi dưới tên đối tượng ngữ cảnh, `default`, `column`, `record`, `value`, `row_counter`, `extra_context` |
| Luôn luôn | Nội dung luôn được escape khi render; chế độ escape cũ của ngữ cảnh được khôi phục sau đó |
| Có `template_code` | Render từ chuỗi mã |
| Không có | Render từ template theo tên (đã cache) |
| Kết quả rỗng sau khi bỏ khoảng trắng | `self.placeholder` |
| Còn lại | Chuỗi HTML đã render |

---

<a id="u154"></a>

### U154 `ActionsColumn._render_button`
`common/tables/columns.py:330-354` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `action` | tham số | dict | có / không `title`; có / không `icon`; `color` |
| `record` | tham số | bản ghi | dùng để tính lớp và thuộc tính phụ |
| `url` | tham số | str hoặc `None` | `None`; URL |
| `label` | tham số | str hoặc rỗng | rỗng; có |

**Output**: chuỗi HTML

| Điều kiện | Kết quả |
|---|---|
| Có `label` | Lớp `btn btn-sm btn-<color>` + lớp phụ; nội dung có nhãn đã escape |
| Không có `label` | Lớp `table-action` + lớp phụ |
| Có `title` và có `label` | Thuộc tính `title="<title>"` |
| Có `title`, không có `label` | Thuộc tính `aria-label`, `data-toggle="tooltip"`, `data-tooltip`, `data-placement="left"` |
| Không có `title` | Không có thuộc tính tiêu đề |
| Có `icon` | Biểu tượng đứng đầu nội dung |
| `url` = `None` | `<button type="button" …>` |
| Có `url` | `<a href="<url đã escape>" …>` |

---

<a id="u155"></a>

### U155 `ChoiceFilter._grouped_choices`
`common/tables/filters.py:311-321` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.choices` | self | list lựa chọn `(value, label, group)` | rỗng; không nhóm; cùng nhóm liền nhau; cùng nhóm không liền nhau |

**Output**: list

| Điều kiện | Kết quả |
|---|---|
| Không có lựa chọn | `[]` |
| Lựa chọn không có nhóm | Phần tử `(value, label)` |
| Có nhóm, trùng nhóm của phần tử ngay trước | Thêm `(value, label)` vào nhóm đó |
| Có nhóm, khác nhóm trước hoặc là phần tử đầu | Phần tử mới `(tên nhóm, [(value, label)])` |

---

<a id="u156"></a>

### U156 `TableFilterSet.values`
`common/tables/filters.py:506-522` · thuộc tính (cached) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.apply_initials` | self | bool | True; False |
| `self.data` | request | `QueryDict` | không có tham số lọc nào; có |
| mỗi bộ lọc | self | — | tham số có trong dữ liệu / không; bộ lọc khả dụng / không |

**Output**: dict tên bộ lọc → giá trị

| Điều kiện | Kết quả |
|---|---|
| `apply_initials` và không có tham số nào | Áp giá trị khởi tạo vào dữ liệu trước khi đọc |
| Có tham số của bộ lọc nhưng bộ lọc không khả dụng | Giá trị = kết quả đọc từ dữ liệu rỗng (bỏ qua tham số) |
| Còn lại | Giá trị = kết quả đọc từ dữ liệu |
| Luôn luôn | Gán giá trị vào `value` của từng bộ lọc |

---

<a id="u157"></a>

### U157 `task_cleanup_file`
`common/tasks.py:54-88` · hàm (tác vụ nền) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `model` | tham số | str | `Answer`, `Cachedfile`, `Event`, `Profilepicture`, `Resource`, `Speakerinformation`, `Submission`, `User`; tên khác |
| `pk`, `field` | tham số | — | bản ghi còn / đã xóa |
| `path` | tham số | str | trùng file bản ghi đang dùng; khác; file còn / không còn trên đĩa |
| xóa file | môi trường | — | thành công; `OSError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `model` không trong danh sách | Không làm gì |
| Bản ghi còn và trường file vẫn trỏ tới `path` | Không xóa |
| File tại `path` không còn | Không làm gì |
| Còn lại | Xóa file khỏi kho lưu trữ |
| Xóa lỗi | Ghi log "Deleting file … failed.", không ném lỗi |

---

<a id="u158"></a>

### U158 `datetimerange`
`common/templatetags/datetimerange.py:48-74` · hàm (filter template) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start` | tham số | `datetime` hoặc rỗng | — |
| `end` | tham số | `datetime` hoặc rỗng | rỗng; cùng ngày với `start` (theo múi giờ hiện tại); khác ngày |
| múi giờ hiện tại | môi trường | tz | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cả hai rỗng | `""` |
| Không có `end` | Ngày giờ ngắn của `start` |
| Cùng ngày | `<span class="timerange-block">ngày giờ bắt đầu–giờ kết thúc</span>` (dấu `–` không khoảng trắng) |
| Khác ngày | `<span class="timerange-block">ngày giờ bắt đầu – ngày giờ kết thúc</span>` |

---

<a id="u159"></a>

### U159 `daterange_es`
`common/text/daterange.py:37-59` · hàm · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `date_from`, `date_to` | tham số | `date` | cùng ngày; cùng tháng khác ngày; cùng năm khác tháng; khác năm |
| ngôn ngữ hiện tại | môi trường | — | tiếng Tây Ban Nha (tên tháng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cùng ngày | Ngày theo `DATE_FORMAT` |
| Cùng tháng | `"<d1> - <d2> de <Tháng> de <năm>"` |
| Cùng năm, khác tháng | `"<d1> de <Tháng1> - <d2> de <Tháng2> de <năm>"` |
| Khác năm | `""` |

---

<a id="u160"></a>

### U160 `Button.__init__`
`common/ui.py:23-55` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `label`, `color`, `size`, `_type` | tham số | str | rỗng (dùng mặc định của lớp); có |
| `icon` | tham số | str hoặc `None` | `None`; `""`; có |
| `name`, `value`, `extra_classes`, `_id` | tham số | — | bất kỳ |

**Output** (thuộc tính của nút)

| Điều kiện | Kết quả |
|---|---|
| `label` / `color` / `size` / `_type` khác rỗng | Dùng giá trị truyền vào |
| Rỗng | Dùng mặc định của lớp |
| `icon` khác rỗng | Dùng `icon` |
| `icon` = `""` | Dùng icon mặc định của lớp |
| `icon` = `None` | `None` (không có icon) |
| Luôn luôn | `name`, `value`, `extra_classes`, `id` giữ nguyên; `template_context` liệt kê 9 khóa đưa vào template |

---

<a id="u161"></a>

### U161 `OrgaTableMixin.get_paginate_by`
`common/views/generic.py:672-686` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.table_class` | self | lớp hoặc rỗng | có; không |
| `self._table_page_size` | self | int, rỗng, hoặc chưa đặt | chưa đặt; rỗng; có (ngoài / trong giới hạn) |
| số dòng yêu cầu trên URL | request | int hoặc rỗng | — |
| `self.paginate_by` | self | int hoặc rỗng | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có lớp bảng và chưa đặt `_table_page_size` | `None` (bảng tự phân trang) |
| Còn lại | Giá trị đầu tiên khác rỗng theo thứ tự: số dòng yêu cầu → số đã lưu (giới hạn trong khoảng cho phép) → `paginate_by` → `DEFAULT_PAGINATION` |

---

<a id="u162"></a>

### U162 `OrgaTableMixin.get_table_pagination`
`common/views/generic.py:712-728` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table.is_dragsort` | tham số | bool | True; False |
| tham số `paginate` | request | str | `"0"`; khác |
| `self.is_table_print` | self | bool | True; False |
| cấu hình phân trang của lớp cha | self | dict hoặc False | — |
| người dùng | request | `User` | đã đăng nhập; ẩn danh |
| số dòng yêu cầu trên URL | request | int hoặc rỗng | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Bảng kéo thả | `False` |
| Đang in và `paginate=0` | `False` |
| Còn lại | Cấu hình phân trang của lớp cha |
| Có phân trang, đã đăng nhập, có số dòng yêu cầu | Lưu số dòng vào tùy chọn `tables.<tên bảng>.page_size` của người dùng |

---

<a id="u163"></a>

### U163 `AsyncFileDownloadMixin.handle_async_download`
`common/views/mixins.py:548-566` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `cached_file` | request | str | không có; id không hợp lệ; id không tồn tại; file tồn tại nhưng thuộc phiên khác / không có nội dung; file hợp lệ của phiên |
| tham số `async_id` | request | str | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `cached_file` hợp lệ | Phản hồi tải file |
| `cached_file` có nhưng không hợp lệ | Thông báo lỗi "Export file not found. Please try again."; chuyển hướng tới trang lỗi |
| Có `async_id` | Kết quả kiểm tra tác vụ (U063) |
| Không có cả hai | Bắt đầu tác vụ tải mới |

---

<a id="u164"></a>

### U164 `AsyncTaskProgressMixin._check_task_progress`
`common/views/mixins.py:719-748` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `async_id` | request | str | phải có |
| trạng thái tác vụ | Celery | — | chưa xong (`PROGRESS` có thông tin dict / trạng thái khác); xong thành công; xong thất bại |
| header `HX-Request` | request | str | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Xong thành công | Xử lý kết quả; chuyển hướng tới URL thành công |
| Xong thất bại | Thông báo lỗi; chuyển hướng tới URL lỗi |
| — HTMX | Chuyển hướng kiểu HTMX |
| — Không HTMX | Chuyển hướng thường |
| Chưa xong | Ngữ cảnh gồm `async_id`, `back_url`, `async_task_title`; thêm các khóa tiến độ nếu trạng thái `PROGRESS` với thông tin dict |
| — HTMX | Fragment tiến độ |
| — Không HTMX | Trang tiến độ |

---

<a id="u165"></a>

### U165 `custom_domain_points_to_site`
`event/validators/event.py:114-146` · hàm · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str (URL `https://…`) | rỗng; có |
| `SITE_HOST` | cấu hình | str | rỗng; có |
| `custom_resolution` | tham số | (tên chuẩn, tập IP) hoặc `None` | `None` (tự phân giải, có thể lỗi); có |
| phân giải DNS của `SITE_HOST` | mạng | — | thành công; lỗi |

**Output**: `True` = không cần cảnh báo

| Điều kiện | Kết quả |
|---|---|
| `value` rỗng hoặc `SITE_HOST` rỗng | `True` |
| Không phân giải được tên miền riêng | `True` |
| Không phân giải được `SITE_HOST` | Ghi log cảnh báo; `True` |
| Cùng tên chuẩn (CNAME) hoặc có IP chung | `True` |
| Còn lại | `False` |

---

<a id="u166"></a>

### U166 `ReviewAssignmentForm.__init__`
`orga/forms/review.py:36-70` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `review_mapping` | tham số | dict hoặc rỗng | — |
| `reviewers` | tham số | QuerySet hoặc `None` | `None`; có |
| `submissions` | tham số | QuerySet hoặc `None` | `None`; có |
| nhóm review của sự kiện | DB | list `Team` | giới hạn track / không giới hạn |

**Output** (trạng thái form)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `review_mapping` = giá trị truyền vào hoặc `{}` |
| `reviewers` = `None` | Người review của sự kiện, theo tên |
| `submissions` = `None` | Bài của sự kiện, theo tiêu đề |
| Nhóm giới hạn track | Thành viên được thêm vào `reviewers_by_track[track]` cho từng track |
| Nhóm không giới hạn | Thành viên được thêm vào `reviewers_by_track[None]` |

---

<a id="u167"></a>

### U167 `AddSpeakerForm.__init__`
`orga/forms/submission.py:96-133` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | số ngôn ngữ có tên < 2; ≥ 2 |
| `submission` | tham số | `Submission` hoặc `None` | — |
| `standalone` | tham số | bool | True; False |
| form đã gửi | — | — | đã gửi (bound); chưa |
| biến thể thư mời đã lưu | self | dict ngôn ngữ → `{subject, text}` | có cho ngôn ngữ sự kiện; không |

**Output** (cấu hình form)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `created_profile` = False; ô chọn diễn giả tìm kiếm qua URL tìm diễn giả của sự kiện |
| `standalone` | Không cho chọn diễn giả đã có (ghi chú "This speaker already exists."); mặc định gửi lời mời; mẫu = lời mời diễn giả độc lập |
| Không `standalone` | Mẫu = lời mời diễn giả mới |
| Sự kiện < 2 ngôn ngữ | Bỏ trường `locale` |
| ≥ 2 ngôn ngữ | `locale` có lựa chọn các ngôn ngữ, mặc định ngôn ngữ sự kiện |
| Form chưa gửi | Tiêu đề và nội dung thư mời mặc định = biến thể đã lưu, không có thì render từ mẫu (U359) |

---

<a id="u168"></a>

### U168 `AddSpeakerForm._resolve_speaker`
`orga/forms/submission.py:241-257` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `speaker` | form | `SpeakerProfile` hoặc khác | là hồ sơ; khác |
| `email` | form | str | rỗng; trùng hồ sơ có sẵn trong sự kiện; mới |
| `name`, `locale` | form | str | — |
| `user` | tham số | `User` | người thực hiện |

**Output**: `SpeakerProfile`

| Điều kiện | Kết quả |
|---|---|
| `speaker` là hồ sơ | Hồ sơ đó |
| Email trùng hồ sơ có sẵn | Hồ sơ có sẵn |
| Còn lại | Hồ sơ mới (tên, email, ngôn ngữ; rỗng thành `None`), ghi nhật ký bởi `user`; `created_profile` = True |

---

<a id="u169"></a>

### U169 `QuestionView.get_context_data`
`orga/views/cfp.py:383-413` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ngữ cảnh lớp cha | self | dict | có / không có `form` |
| `self.action` | self | str | `list`; `detail`; khác |
| quyền tạo | self | bool | — |
| `self.object` | self | `Question` hoặc rỗng | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Có `form` | Thêm `formset` (lựa chọn của câu hỏi) |
| `list` | Thêm `tablist` (nhãn theo đối tượng), `tables`; có quyền tạo thì thêm `create_url` |
| Có câu hỏi | Thêm tóm tắt câu trả lời theo phạm vi bài và diễn giả; `grouped_answers_json` |
| Có câu hỏi và `detail` | Thêm `base_search_url`, `filterset`, `filter_table_name` |

---

<a id="u170"></a>

### U170 `EventLive.post`
`orga/views/event.py:228-253` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `action` | request (POST) | str | `activate`; khác |
| sự kiện công khai | DB | bool | True; False |
| kết quả kích hoạt | — | — | có lỗi; thành công (kèm thông báo phụ) |

**Output**: chuyển hướng tới trang quản trị sự kiện, kèm thông báo

| Điều kiện | Kết quả |
|---|---|
| `activate`, đã công khai | "This event was already live." |
| `activate`, chưa công khai, kích hoạt lỗi | Thông báo lỗi (các lỗi render Markdown); sự kiện vẫn ẩn |
| `activate`, chưa công khai, thành công | Sự kiện công khai; "This event is now public." + các thông báo phụ |
| Khác, đang ẩn | "This event was already hidden." |
| Khác, đang công khai | Ẩn sự kiện; "This event is now hidden." |

---

<a id="u171"></a>

### U171 `BulkReview.post`
`orga/views/review.py:341-375` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `_submission` | request (POST) | str | mã bài trong danh sách; không có |
| request HTMX | request | bool | có; không |
| review sẵn có của người dùng | DB | `Review` hoặc rỗng | — |
| dữ liệu form | request | — | hợp lệ (có / không thay đổi); không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm thấy bài, HTMX | 404 |
| Không tìm thấy bài, thường | Thông báo lỗi lưu; chuyển hướng về trang hiện tại |
| Hợp lệ | Lưu nếu có thay đổi |
| — Thường | "saved"; chuyển hướng về trang hiện tại |
| — HTMX | Fragment dòng với trạng thái `saved` |
| Không hợp lệ, thường | Thông báo lỗi; chuyển hướng |
| Không hợp lệ, HTMX | Fragment dòng với trạng thái `error` |

---

<a id="u172"></a>

### U172 `TalkList.post`
`orga/views/schedule.py:311-338` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start` | JSON | str ISO hoặc thiếu | thiếu (dùng giờ bắt đầu sự kiện); có |
| `end`, `duration` | JSON | str ISO, số | thiếu; có |
| `room` | JSON | id hoặc `{id}` | thiếu; phòng hiển thị; phòng ẩn / không tồn tại |
| `slot_type`, `title` | JSON | str | thiếu (`break`); có |

**Output**: `JsonResponse`

| Điều kiện | Kết quả |
|---|---|
| Không có phòng hợp lệ | 400 `{"error": "Room unavailable."}` |
| Còn lại | Tạo slot trong lịch nháp với loại, phòng, giờ, mô tả = `title`; đưa tác vụ cập nhật thay đổi lịch vào hàng đợi; trả dữ liệu slot |

---

<a id="u173"></a>

### U173 `UserEventPreferences._retrieve_parent`
`person/models/preferences.py:46-71` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `path` | tham số | str dạng `a.b.c` | 1 cấp; nhiều cấp |
| `create` | tham số | bool | True; False (mặc định) |
| khóa trung gian trong `preferences` | self | — | là dict; tồn tại nhưng không phải dict; không tồn tại |

**Output**: `(dict cha, khóa cuối)`

| Điều kiện | Kết quả |
|---|---|
| Mọi khóa trung gian là dict | `(dict cha, khóa cuối)` |
| Gặp khóa không phải dict, `create` | `TypeError` "Key '<đường dẫn>' is a leaf node; cannot assign new keys" |
| Gặp khóa không phải dict, không `create` | `(None, khóa cuối)` |
| Gặp khóa không tồn tại, `create` | Tạo dict rỗng và đi tiếp |
| Gặp khóa không tồn tại, không `create` | `(None, khóa cuối)` |

---

<a id="u174"></a>

### U174 `merged_speaker_availabilities`
`schedule/domain/availability.py:24-53` · hàm · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | `Schedule` | — |
| slot có bài | DB | list | rỗng; có |
| số diễn giả của bài có lịch rảnh | DB | int | 0; 1; ≥ 2 |

**Output**: dict `{id slot: [Availability]}`

| Điều kiện | Kết quả |
|---|---|
| Không diễn giả nào có lịch rảnh | `[]` |
| Một diễn giả có lịch rảnh | Hợp các khoảng rảnh của người đó |
| Nhiều diễn giả có lịch rảnh | Giao các khoảng rảnh của họ |

---

<a id="u175"></a>

### U175 `build_slot_vevent`
`schedule/domain/ical.py:25-51` · hàm · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `slot` | tham số | `TalkSlot` | đủ giờ bắt đầu, giờ kết thúc, phòng, bài; thiếu một trong số đó |
| `calendar` | tham số | `icalendar.Calendar` | — |
| `creation_time` | tham số | datetime hoặc `None` | `None` (bây giờ, UTC); có |
| `netloc` | tham số | str hoặc `None` | `None` (theo sự kiện); có |

**Output**: `None`; `calendar` có thêm VEVENT

| Điều kiện | Kết quả |
|---|---|
| Slot thiếu thông tin | Không thêm gì |
| Còn lại | VEVENT: `summary` "<tiêu đề> - <tên diễn giả>", `dtstamp`, `location` tên phòng, `uid` `pretalx-<slug>-<mã><hậu tố slot>@<netloc>`, `dtstart` / `dtend` giờ địa phương, `description` tóm tắt, `url` trang công khai; chuỗi đã bỏ ký tự điều khiển |

---

<a id="u176"></a>

### U176 `TalkSlot.clean`
`schedule/models/slot.py:138-154` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start`, `end` | self | datetime hoặc `None` | trong khoảng sự kiện; ngoài; `start > end` |
| phòng | self | `Room` hoặc `None` | không có; hiển thị; ẩn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có lỗi | `ValidationError` dict theo trường (gộp tất cả): `start` / `end` ngoài sự kiện (U177); `end` thêm lỗi thứ tự giờ; `room` = lỗi "phòng bị ẩn" |
| Không lỗi | `None` |

---

<a id="u177"></a>

### U177 `validate_slot_within_event`
`schedule/validators/slot.py:8-14` · hàm · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | datetime hoặc `None` | `None`; `< from`; `= from`; trong khoảng; `= to`; `> to` |
| `event` | tham số | `Event` hoặc `None` | `None`; có (`datetime_from` / `datetime_to` có hoặc `None`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` hoặc `event` rỗng | `None` |
| Có `from` và `value < from` | `ValidationError` "Scheduled times cannot be before the event starts." |
| Có `to` và `value > to` | `ValidationError` "Scheduled times cannot be after the event ends." |
| Còn lại (kể cả đúng bằng biên) | `None` |

---

<a id="u178"></a>

### U178 `InfoForm.clean_additional_speaker`
`submission/interfaces/forms/submission.py:284-308` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `additional_speaker` | form | list email | rỗng; có |
| bài | self | `Submission` | chưa lưu; đã lưu |
| lời mời sẵn có của bài | DB | list email | email đã mời (so không phân biệt hoa thường) / chưa |
| số diễn giả hiện có, số lời mời chờ | DB | int | — |
| giới hạn diễn giả (U310) | DB | int | tổng ≤ giới hạn; > giới hạn |

**Output**: list email

| Điều kiện | Kết quả |
|---|---|
| Rỗng | Danh sách rỗng |
| Bài chưa lưu | Kiểm tra giới hạn với hiện có = 1, chờ = 0, thêm = số email |
| Bài đã lưu | Kiểm tra giới hạn với hiện có, chờ thực tế, thêm = số email chưa được mời |
| — Không có email mới | Không kiểm tra |
| Vượt giới hạn | `ValidationError` (U310) |
| Còn lại | Danh sách email |

---

<a id="u179"></a>

### U179 `SpeakerOrgaSerializer.__init__`
`api/serializers/speaker.py:115-124` · phương thức (khởi tạo) · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self (context) | `Event` hoặc `None` | có; không |
| `self.fields` | self | dict trường | có / không có `avatar`, `availabilities` |
| `cfp.request_avatar`, `cfp.require_avatar` | cấu hình | bool | không thu thập; thu thập tùy chọn; bắt buộc |
| `cfp.request_availabilities`, `cfp.require_availabilities` | cấu hình | bool | tương tự |

**Output** (thay đổi tập trường của serializer, xét riêng từng trường `avatar` và `availabilities`)

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện, hoặc serializer không có trường đó | Không thay đổi |
| CfP không thu thập trường đó | Trường bị xóa khỏi serializer |
| CfP bắt buộc trường đó | Trường được đặt `required = True` |
| CfP thu thập nhưng không bắt buộc | Giữ nguyên |

---

<a id="u180"></a>

### U180 `SubmissionSerializer.get_tags`
`api/serializers/submission.py:268-277` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj.tags` | DB | list `Tag` | rỗng; có tag công khai; có tag nội bộ |
| `context["public_tags"]` | self (context) | bool, mặc định True | True; False |
| tham số `expand` có `tags` | request | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `public_tags` = True | Chỉ lấy các tag công khai |
| `public_tags` = False | Lấy mọi tag |
| Không mở rộng `tags` | Danh sách pk của các tag được lấy |
| Có mở rộng `tags` | Dữ liệu serialize của các tag được lấy |

---

<a id="u181"></a>

### U181 `FeedbackViewSet.get_queryset`
`api/views/feedback.py:72-91` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user` | request | `User` | vô danh; đã đăng nhập |
| `self.event` | self | `Event` | — |
| tham số `expand` | request | danh sách trường | rỗng; có `submission`; có `speaker`; có `submission.track` / `submission.submission_type` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Người dùng vô danh | Queryset rỗng |
| Còn lại | Queryset phản hồi của các bài thuộc sự kiện. Tập bản ghi không phụ thuộc `expand`; `expand` chỉ quyết định dữ liệu liên quan được nạp kèm (bài, loại bài, track, người dùng và ảnh của diễn giả) |

---

<a id="u182"></a>

### U182 `RequestRequire.get_help_text`
`cfp/forms.py:160-181` · phương thức tĩnh · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | str hoặc `None` | rỗng; có giá trị |
| `min_length` | tham số | int hoặc `None` | rỗng (`None` hoặc 0); ≥ 1 |
| `max_length` | tham số | int hoặc `None` | rỗng (`None` hoặc 0); ≥ 1 |
| `count_in` | tham số | str, mặc định `"chars"` | `"chars"`; `"words"`; giá trị khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `min_length` và `max_length` đều rỗng | Trả về `text` nguyên vẹn (kể cả `None`) |
| Có giới hạn, `count_in` không phải `"chars"`/`"words"` | `KeyError` |
| Có cả min và max | `text` + " " + "Please write between {min} and {max} characters." (hoặc "… words.") |
| Chỉ có min | `text` + " " + "Please write at least {min} characters." (hoặc "… words.") |
| Chỉ có max | `text` + " " + "Please write at most {max} characters." (hoặc "… words.") |
| Có giới hạn, `text` rỗng | Chỉ có câu hướng dẫn, không có khoảng trắng đầu |

---

<a id="u183"></a>

### U183 `RequestRequire.validate_tag_count`
`cfp/forms.py:217-225` · phương thức tĩnh (validator) · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | list / queryset tag, hoặc `None` | số thẻ `n`; rỗng có `n` = 0 |
| `min_number` | tham số | int hoặc `None` | rỗng (không giới hạn); ≥ 1 |
| `max_number` | tham số | int hoặc `None` | rỗng (không giới hạn); ≥ 1 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| (min rỗng hoặc `n ≥ min`) và (max rỗng hoặc `n ≤ max`) | Không lỗi |
| min có giá trị và `n < min`, hoặc max có giá trị và `n > max` | `ValidationError`: câu hướng dẫn số thẻ ("Please select between {min} and {max} tags.", "… exactly {n} tags.", "… at least …", "… at most …") + " You selected {n} tags." |

**Tùy chọn**
- Biên: `n = min` và `n = max` hợp lệ; `n = min - 1` và `n = max + 1` lỗi.

---

<a id="u184"></a>

### U184 `TableExportForm._get_ordering`
`common/forms/exports.py:163-170` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `ordering` trong dữ liệu gửi lên | request | list | có; không có |
| thứ tự của cấu hình đã lưu | DB | list hoặc rỗng | cấu hình đã lưu; cấu hình mới |
| `initial["ordering"]` | tham số | list hoặc rỗng | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form được gửi có `ordering` | Thứ tự được gửi |
| Có cấu hình đã lưu | Thứ tự đã lưu |
| Còn lại | Thứ tự trong giá trị khởi tạo, hoặc rỗng |
| Luôn luôn | Danh sách được bảng chuẩn hóa (`table.resolve_ordering`) trước khi trả về |

---

<a id="u185"></a>

### U185 `LogMixin.delete`
`common/models/mixins.py:181-192` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `skip_log` | tham số | bool | True; False |
| `log_kwargs` | tham số | dict hoặc `None` | — |
| `self.log_parent` | self | đối tượng hoặc rỗng | rỗng; có nhưng không có `log_action`; có `log_action` |
| `self.log_prefix` | self | str hoặc rỗng | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Đối tượng bị xóa; trả kết quả xóa của Django |
| Không `skip_log`, có cha có `log_action`, có tiền tố | Cha ghi nhật ký `"<tiền tố>.delete"` với `log_kwargs` (hoặc `{}`) |
| Còn lại | Không ghi nhật ký |

---

<a id="u186"></a>

### U186 `PretalxTable._validate_ordering`
`common/tables/table.py:422-433` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `ordering` | tham số | list chuỗi hoặc rỗng | `None` / `[]`; trường sắp xếp được; không sắp xếp được; trùng cột (kể cả `x` và `-x`) |
| cột sắp xếp được | self | tập tên | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `ordering` rỗng | Trả nguyên giá trị (`None` hoặc `[]`) |
| Còn ít nhất một trường hợp lệ | List các trường hợp lệ, mỗi cột chỉ giữ lần xuất hiện đầu |
| Không trường nào hợp lệ | `None` |

---

<a id="u187"></a>

### U187 `validate_key`
`common/text/css.py:112-130` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `key` | tham số | str | thuộc danh sách thuộc tính CSS cho phép; bắt đầu bằng `background` / `border` / `margin` / `padding`; khác |
| `style[key]` | tham số | str | các giá trị cách nhau bằng dấu cách: từ khóa cho phép; khớp mẫu giá trị hợp lệ; không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thuộc tính cho phép | Không lỗi |
| Họ `background` / `border` / `margin` / `padding`, mọi giá trị hợp lệ | Không lỗi |
| Họ trên, có giá trị không hợp lệ | `ValidationError` "“<value>” is not allowed as attribute of “<key>”" |
| Thuộc tính khác | `ValidationError` "You are not allowed to include “<key>” keys in your CSS." |

---

<a id="u188"></a>

### U188 `validate_attendee_signup_settings`
`event/validators/event.py:26-39` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | `None`; không phải dict; dict không có / rỗng `signup_domains`; `signup_domains` không phải list; list tên miền hợp lệ / có tên miền sai |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `None` | Hợp lệ |
| Không phải dict | `ValidationError` mã `not_dict` |
| `signup_domains` không có / rỗng | Hợp lệ |
| `signup_domains` không phải list | `ValidationError` mã `domains_not_list` |
| Có tên miền sai | Lỗi kiểm tra tên miền |
| Còn lại | Hợp lệ |

---

<a id="u189"></a>

### U189 `assert_rendered`
`mail/domain/render.py:24-42` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `subject`, `text` | tham số | chuỗi | `FormattedString`; `SafeString`; kiểu khác (kể cả `None`, str thường) |
| `text_html` | tham số | chuỗi hoặc `None` | `None`; `FormattedString` / `SafeString`; kiểu khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `subject` hoặc `text` sai kiểu | `TypeError` "Mail <tên> must be a FormattedString or SafeString, got <kiểu>." |
| `text_html` sai kiểu (khác `None`) | `TypeError` "Mail text_html must be a FormattedString or SafeString or None, got <kiểu>." |
| Còn lại | Không lỗi |

---

<a id="u190"></a>

### U190 `HtmlExportDownloadView.get`
`orga/views/exports.py:368-376` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `async_id` / `cached_file` | request | str | có; không |
| id file xuất đã cache | cache sự kiện | str hoặc rỗng | không; có, file còn; có, file không còn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có tham số, file cache còn | Phản hồi tải file đó |
| Không có tham số, id cache có nhưng file không còn | Xóa id khỏi cache; xử lý tải bất đồng bộ |
| Còn lại | Xử lý tải bất đồng bộ (U163) |

---

<a id="u191"></a>

### U191 `create_speaker_profile`
`person/domain/profile.py:21-41` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `name` | tham số | str hoặc `None` | rỗng / `None`; có |
| `email` | tham số | str hoặc `None` | rỗng / `None`; có |
| `locale` | tham số | str hoặc `None` | rỗng / `None`; có |
| `log_user` | tham số | `User` hoặc `None` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có cả `name` lẫn `email` | `ValueError` |
| Còn lại | Hồ sơ diễn giả mới (nguồn ban tổ chức); giá trị rỗng lưu thành `None`; ghi nhật ký `pretalx.speaker.create` với email và tên hiển thị |

---

<a id="u192"></a>

### U192 `shred_user`
`person/domain/user.py:104-131` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | — |
| bài người dùng là diễn giả (kể cả đã ẩn) | DB | — | có; không |
| nhóm của người dùng | DB | — | có; không |
| câu trả lời của người dùng (tư cách diễn giả / thuộc bài của họ) | DB | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có bất kỳ bài / nhóm / câu trả lời nào | `UserDeletionError` (đề nghị vô hiệu hóa thay vì xóa) |
| Còn lại | Xóa nhật ký về người dùng; bỏ liên kết người thực hiện ở nhật ký do họ tạo; xóa file; xóa từng câu trả lời review của họ; xóa phản hồi; gửi tín hiệu xóa; xóa tài khoản |

---

<a id="u193"></a>

### U193 `get_client_ip`
`person/interfaces/forms/auth.py:41-58` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `TRUSTED_PROXY_COUNT` (`count`) | settings | int | 0; ≥ 1 |
| `X-Forwarded-For` | header | str | thiếu / rỗng; số mục khác rỗng < `count`; = `count`; > `count` |
| `REMOTE_ADDR` | request | str hoặc `None` | — |

**Output**: str hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| `count` > 0, có header, số mục ≥ `count` | Mục thứ `count` tính từ phải (đã bỏ khoảng trắng) |
| Còn lại | `REMOTE_ADDR` |

---

<a id="u194"></a>

### U194 `update_review_phase`
`submission/domain/review.py:94-112` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giai đoạn đang hoạt động | DB | `ReviewPhase` hoặc `None` | không có; còn trong thời hạn; ngoài thời hạn |
| các giai đoạn của sự kiện | DB | list | có / không có giai đoạn trong thời hạn |
| thời điểm hiện tại | hệ thống | datetime | — |

**Output**: `ReviewPhase` hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| Giai đoạn đang hoạt động còn hạn | Giai đoạn đó, không đổi gì |
| Giai đoạn đang hoạt động hết hạn | Tắt giai đoạn đó, rồi xét tiếp |
| Có giai đoạn đầu tiên trong thời hạn | Kích hoạt và trả giai đoạn đó |
| Không có | `None` |

---

<a id="u195"></a>

### U195 `QuestionsForm.save`
`submission/interfaces/forms/question.py:361-389` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission`, `speaker`, `review` | tham số | đối tượng hoặc `None` | `None` (dùng giá trị của form); có (ghi đè cho lần gọi này) |
| dữ liệu đã làm sạch | form | dict | rỗng; có câu hỏi đích bài / diễn giả / reviewer |

**Output**: `None`; câu trả lời được lưu

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi có đích không có đối tượng tương ứng | `ValueError` "Cannot save answer to question <pk>: no <đích> target object available." |
| Còn lại | Lưu câu trả lời cho từng câu hỏi vào đối tượng đích; trường giữ câu trả lời mới |

---

<a id="u196"></a>

### U196 `SubmissionInfoForm._configure_submission_types`
`submission/interfaces/forms/submission.py:139-156` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| CfP yêu cầu thời lượng | DB | bool | True; False |
| loại bài bị khóa | self | bool | True; False |
| loại bài được chọn (U083) | — | QuerySet, bool | — |
| trường `duration` | form | — | không có; bắt buộc; không bắt buộc |

**Output**: form đã cấu hình

| Điều kiện | Kết quả |
|---|---|
| CfP yêu cầu thời lượng | Không hiện thời lượng mặc định trong lựa chọn loại bài |
| Loại bài bị khóa | Trường loại bài chỉ có các loại được phép và bị vô hiệu hóa |
| Còn lại | Gắn lựa chọn loại bài (theo giới hạn mã) |
| — Có trường loại bài và trường thời lượng không bắt buộc | Thêm gợi ý thời lượng mặc định vào mô tả trường thời lượng |

---

<a id="u197"></a>

### U197 `SubmissionOrgaForm.clean`
`submission/interfaces/forms/submission.py:474-499` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start`, `end` | form | datetime hoặc rỗng | thứ tự hợp lệ; `start > end` |
| `room` | form | `Room` hoặc rỗng | có; không |

**Output**: dữ liệu (các lỗi có thể đồng thời)

| Điều kiện | Kết quả |
|---|---|
| Thứ tự giờ không hợp lệ | Lỗi ở `end` |
| Có phòng, không có giờ bắt đầu | Lỗi "You cannot assign a room without setting the start time as well." ở `room` |
| Có giờ bắt đầu, không có phòng | Lỗi "You cannot set a start time without assigning the room as well." ở `start` |
| Còn lại | Không lỗi |

---

<a id="u198"></a>

### U198 `Submission.active_resources`
`submission/models/submission.py:635-643` · thuộc tính (cached) · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tài nguyên của bài | DB | list | có link; có tệp (tên khác / bằng `"None"`); không có cả hai |

**Output**: list tài nguyên

| Điều kiện | Kết quả |
|---|---|
| Có link, hoặc có tệp tên khác `"None"` | Có trong danh sách |
| Còn lại | Bị loại |
| — Thứ tự | Theo link tăng dần (tài nguyên tệp xem link là `""`, đứng trước) |

---

<a id="u199"></a>

### U199 `Submission.requires_signup`
`submission/models/submission.py:683-694` · thuộc tính (cached) · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giá trị annotate | self | bool hoặc `None` | có; `None` |
| `attendee_signup_required` của bài | DB | bool hoặc `None` | True; False; `None` |
| track | DB | — | không có; có (yêu cầu / không) |
| loại bài | DB | — | chưa có; có (yêu cầu / không) |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Có giá trị annotate | Giá trị đó |
| Bài có giá trị riêng | Giá trị đó |
| Chưa có loại bài | Track yêu cầu đăng ký hay không |
| Còn lại | Track hoặc loại bài yêu cầu đăng ký |

---

<a id="u200"></a>

### U200 `validate_option_count`
`submission/validators/question.py:31-38` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | list hoặc rỗng | rỗng; có (kể cả trùng lặp) |
| `min_number`, `max_number` | tham số | int hoặc `None` | `None` / 0; có |

**Output** (số lựa chọn = số phần tử khác nhau)

| Điều kiện | Kết quả |
|---|---|
| Có min và số lựa chọn < min | `ValidationError` "<hướng dẫn U147> You selected <n> options." |
| Có max và số lựa chọn > max | `ValidationError` như trên |
| Còn lại (kể cả đúng bằng biên) | `None` |

---

<a id="u201"></a>

### U201 `event_talk_urls`
`agenda/html_export.py:83-90` · hàm (generator) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `event.talks` | DB | danh sách slot đã công bố | rỗng; 1 bài; nhiều bài |
| `talk.public_resources` | DB | danh sách `Resource` | rỗng; có tài nguyên |
| `resource.resource` | DB | file đính kèm hoặc rỗng | rỗng (tài nguyên chỉ là liên kết); có file và có URL; có file nhưng URL rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event.talks` rỗng | Generator không sinh phần tử nào |
| Với mỗi bài | Sinh lần lượt: URL công khai của bài, URL iCal của bài, rồi URL file của từng tài nguyên công khai **có file và có URL** (theo thứ tự tài nguyên) |
| Tài nguyên không có file, hoặc file không có URL | Bỏ qua tài nguyên đó |

**Tùy chọn**
- Mục đích: liệt kê các URL cần đưa vào bản xuất HTML tĩnh của lịch.

---

<a id="u202"></a>

### U202 `ProfileStep.set_data`
`cfp/flow/steps.py:427-438` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | dict dữ liệu form | — |
| `self.request` | self | request hoặc không có | không có; có, phương thức GET; có, POST |
| `POST["avatar_action"]` | request | str | không có / rỗng; `"keep"`; giá trị khác (`upload`, `remove`, `select_<n>`) |

**Output** (session CfP)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `data` được lưu vào session như bước thông thường |
| Request là POST và `avatar_action` khác rỗng, khác `"keep"` | Lưu thêm `avatar_action` vào dữ liệu của bước trong session |
| Còn lại | Không lưu `avatar_action` |

---

<a id="u203"></a>

### U203 `RequestRequire.validate_field_length`
`cfp/forms.py:183-195` · phương thức tĩnh (validator) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str hoặc `None` | độ dài `n` (đếm theo `count_in`; `None` và chuỗi chỉ có khoảng trắng có `n` = 0) |
| `min_length` | tham số | int hoặc `None` | rỗng (không giới hạn); ≥ 1 |
| `max_length` | tham số | int hoặc `None` | rỗng (không giới hạn); ≥ 1 |
| `count_in` | tham số | str | `"chars"` (đếm ký tự, `\r\n` tính 1, bỏ khoảng trắng đầu cuối); `"words"` (đếm cụm có ít nhất một chữ hoặc số) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| (min rỗng hoặc `n ≥ min`) và (max rỗng hoặc `n ≤ max`) | Không lỗi |
| min có giá trị và `n < min` | `ValidationError`: câu hướng dẫn (U182) + " You wrote {n} characters." (hoặc "… words.") |
| max có giá trị và `n > max` | `ValidationError`, cùng dạng thông báo |
| Vi phạm giới hạn và `count_in` không phải `"chars"`/`"words"` | `KeyError` |

**Tùy chọn**
- Biên: `n = min` và `n = max` hợp lệ; `n = min - 1` và `n = max + 1` lỗi.
- Ghi chú: không kiểm tra `min ≤ max`; nếu `min > max` thì mọi giá trị đều lỗi.

---

<a id="u204"></a>

### U204 `I18nLabelMixin.id_for_label`
`common/forms/widgets.py:230-241` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `id_` | tham số | str hoặc rỗng | rỗng; có giá trị |
| `self.locales` | self | list ngôn ngữ | — |
| `self.enabled_locales` | self | tập ngôn ngữ đang bật | không ngôn ngữ nào trong `locales` được bật; có ít nhất một |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `id_` rỗng | `""` |
| Không ngôn ngữ nào trong `locales` đang bật | `""` |
| Còn lại | `"<id_>_<i>"`, với `i` là vị trí (tính từ 0) của ngôn ngữ đầu tiên đang bật trong `locales` |

---

<a id="u205"></a>

### U205 `TableExport.config`
`common/models/exports.py:64-73` · thuộc tính · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table`, `serializer` | self (DB) | str | — |
| `columns`, `ordering` | self (DB) | list hoặc `None` | `None`; list |
| `filters`, `serializer_options` | self (DB) | dict hoặc `None` | `None`; dict |

**Output**: dict cấu hình

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `{table, columns, ordering, filters, serializer, serializer_options}`; `table`, `serializer` giữ nguyên |
| Trường list / dict là `None` | Thành `[]` / `{}` |
| Trường list / dict có giá trị | Bản sao (sửa bản sao không ảnh hưởng đối tượng) |

---

<a id="u206"></a>

### U206 `StaleTolerantGenericForeignKeyDescriptor.__get__`
`common/models/fields.py:44-54` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | đối tượng model hoặc `None` | `None` (truy cập qua lớp); có |
| loại nội dung đích | DB | — | model đích đã bị gỡ (không còn); còn |
| chế độ nạp của `instance` | self | — | `FETCH_RAISE`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Model đích đã bị gỡ | Cache của trường đặt `None`; trả `None` |
| Chế độ nạp `FETCH_RAISE` | Tạm chuyển sang `FETCH_ONE` để đọc, trả đối tượng đích; sau đó (kể cả lỗi) khôi phục `FETCH_RAISE` |
| Còn lại (kể cả `instance` = `None`) | Kết quả đọc thông thường |

---

<a id="u207"></a>

### U207 `filters_to_querydict`
`common/tables/export.py:366-373` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `filters` | tham số | dict hoặc `None` | `None`; `{}`; giá trị là list / tuple; giá trị đơn |

**Output**: `QueryDict` sửa được

| Điều kiện | Kết quả |
|---|---|
| `None` hoặc rỗng | `QueryDict` rỗng |
| Giá trị là list / tuple | Khóa có nhiều giá trị, mỗi giá trị là chuỗi |
| Giá trị đơn | Khóa có một giá trị chuỗi |

---

<a id="u208"></a>

### U208 `PretalxTable._reflect_data_ordering`
`common/tables/table.py:277-288` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| thứ tự của queryset dữ liệu | self | list | không có queryset / rỗng; khóa cuối không phải `pk`; khóa cuối là `pk` hoặc `-pk` |
| `order_by` của các cột | self | — | ánh xạ alias → khóa sắp xếp |

**Output** (`self._order_by`)

| Điều kiện | Kết quả |
|---|---|
| Thứ tự rỗng, hoặc khóa cuối không phải `pk` | Không đổi |
| Khóa cuối là `pk` và các khóa trước khớp cột | `_order_by` = alias cột tương ứng với các khóa trước `pk` |
| Không tách được đoạn nào | Không đổi |

---

<a id="u209"></a>

### U209 `PretalxTable._is_model_field`
`common/tables/table.py:503-512` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `field_name` | tham số | str | trường có trên model; không có |
| `Meta.model` | self | lớp model | không có `Meta`; có `Meta` không có `model`; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có `Meta` hoặc `Meta.model` | `False` |
| Model có trường tên này | `True` |
| Còn lại | `False` |

---

<a id="u210"></a>

### U210 `task_process_image`
`common/tasks.py:17-30` · hàm (tác vụ nền) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `model`, `pk`, `field` | tham số | str, int, str | trỏ tới ảnh có / không có |
| `name` | tham số | str hoặc `None` | `None`; trùng tên ảnh hiện tại; khác |
| `generate_thumbnail` | tham số | bool | — |
| xử lý ảnh | — | — | thành công; lỗi `OSError` / `SyntaxError` / `ValueError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm được ảnh | Không làm gì |
| `name` khác `None` và khác tên ảnh hiện tại | Không làm gì (ảnh đã bị thay) |
| Còn lại | Ảnh được xử lý (U052) không giới hạn phạm vi sự kiện |
| Xử lý lỗi | Ghi log "Could not process image …", không ném lỗi |

---

<a id="u211"></a>

### U211 `apply_date_edit`
`event/domain/event.py:361-391` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | ngày mới |
| `old_event` | tham số | `Event` | ngày cũ |
| lịch WIP | DB | — | có / không có slot đã xếp giờ |
| quan hệ ngày cũ / mới | — | — | dời cả hai đầu; chỉ đổi một đầu; dài hơn; ngắn hơn; không đổi |

**Output** (thay đổi lịch WIP)

| Điều kiện | Kết quả |
|---|---|
| Không có slot đã xếp giờ | Không làm gì |
| Cả ngày bắt đầu và kết thúc đều đổi | Dời mọi slot theo độ lệch ngày bắt đầu |
| Khoảng ngày mới ngắn hơn | Slot có ngày bắt đầu ngoài khoảng mới bị bỏ xếp lịch (giờ và phòng = `None`); lịch rảnh ngoài khoảng mới bị xóa |
| Dài hơn hoặc bằng, chỉ đổi một đầu | Không làm gì |

---

<a id="u212"></a>

### U212 `user_teams_in_organiser`
`event/domain/queries/team.py:54-67` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user.cached_teams` | tham số | list `Team` | rỗng; nhóm thuộc tổ chức khác; thuộc tổ chức |
| `organiser` | tham số | `Organiser` | — |
| `**filters` | tham số | dict trường → giá trị | rỗng; khớp; không khớp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | List các nhóm của người dùng thuộc `organiser` và khớp mọi điều kiện trong `filters` (không có `filters` thì chỉ lọc theo tổ chức) |

---

<a id="u213"></a>

### U213 `can_view_speaker_names`
`orga/rules.py:7-18` · hàm (predicate) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| nhóm review của người dùng trong sự kiện | DB | list `Team` | rỗng; mọi nhóm ép ẩn tên diễn giả; có nhóm không ép |
| giai đoạn review đang bật | DB | `ReviewPhase` hoặc rỗng | không có; cho xem tên; không cho xem tên |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có nhóm review và mọi nhóm đều ép ẩn tên | `False` |
| Có giai đoạn review đang bật cho phép xem tên | `True` |
| Còn lại | `False` |

---

<a id="u214"></a>

### U214 `QuestionView.order_handler`
`orga/views/cfp.py:261-277` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| quyền cập nhật | self | bool | có; không |
| `target` | request (GET) | str | thuộc danh sách đối tượng; không |
| `order` | request (POST) | str | không có; hợp lệ; không phân tích được |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có quyền | Phản hồi từ chối quyền |
| `target` không hợp lệ | `Http404` |
| `order` không phân tích được | 400 "Invalid order parameter" |
| `order` hợp lệ | Sắp xếp lại câu hỏi của đối tượng theo thứ tự mới (ghi nhận người thực hiện); trả trang danh sách |
| Không có `order` | Trang danh sách |

---

<a id="u215"></a>

### U215 `ReviewSubmission.form_valid`
`orga/views/review.py:679-691` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form câu hỏi | self | form | hợp lệ; không |
| form tag | self | form hoặc rỗng | không có; hợp lệ; không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form câu hỏi không hợp lệ | Thông báo lỗi lưu; hiển thị lại form |
| Có form tag không hợp lệ | Thông báo lỗi lưu; hiển thị lại form |
| Còn lại | Lưu review; lưu câu trả lời gắn với review; lưu tag nếu có form tag; kết quả của lớp cha |

---

<a id="u216"></a>

### U216 `ReviewSubmission.post`
`orga/views/review.py:693-706` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `review_submit` | request (POST) | str | `abstain`; `skip_for_now`; khác / thiếu (`save`) |
| danh sách bỏ qua trong phiên | phiên | list | chưa có; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `abstain` | Tạo review rỗng nếu chưa có; chuyển hướng tới trang tiếp theo |
| `skip_for_now` | Thêm bài vào danh sách `<slug>_ignored_reviews` trong phiên; chuyển hướng tới trang tiếp theo |
| Còn lại | Xử lý lưu review bình thường |

---

<a id="u217"></a>

### U217 `ScheduleAvailabilities.get`
`orga/views/schedule.py:358-371` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| phòng hiển thị | DB | list | rỗng; có |
| lịch rảnh của diễn giả theo bài trong lịch nháp | DB | dict | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | JSON `{"talks": {id bài: [khoảng rảnh]}, "rooms": {id phòng: [khoảng rảnh]}}` (dạng rút gọn) |

---

<a id="u218"></a>

### U218 `SubmissionContent._formset`
`orga/views/submission.py:575-596` · thuộc tính (cached) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tài nguyên được bật | self | bool | True; False |
| phương thức request | request | str | `POST`; khác |
| `self.submission` | self | `Submission` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tài nguyên không bật | `None` |
| Còn lại | Formset tài nguyên (prefix `resource`, cho phép xóa, không có form trống) |
| — POST | Gắn dữ liệu và file POST |
| — Có bài | Danh sách tài nguyên của bài; không có bài thì rỗng |

---

<a id="u219"></a>

### U219 `SpeakerLoginInfoForm.clean`
`person/interfaces/forms/auth.py:185-200` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `email` | form | — | đổi; không đổi |
| `password` | form | str | rỗng; có |
| `old_password` | form | str | rỗng; có; đã có lỗi |

**Output**: dữ liệu đã làm sạch

| Điều kiện | Kết quả |
|---|---|
| Đổi email hoặc có mật khẩu mới, `old_password` rỗng và chưa có lỗi | Lỗi `pw_current_required` ở `old_password` |
| Còn lại | Không thêm lỗi |

---

<a id="u220"></a>

### U220 `search_submissions`
`submission/domain/queries/submission.py:91-116` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `qs` | tham số | QuerySet bài | — |
| `query` | tham số | str | rỗng; có |
| `can_view_speakers` | tham số | bool | True; False |
| `fulltext` | tham số | bool | False; True |

**Output**: QuerySet

| Điều kiện | Kết quả |
|---|---|
| `query` rỗng | `qs` nguyên vẹn |
| Không được xem diễn giả | Tìm trên giá trị đã ẩn danh của các trường |
| Còn lại | Bài có trường chứa `query` hoặc có diễn giả khớp (không tìm theo email) |
| — Trường tìm | Mã, tiêu đề; thêm mô tả, tóm tắt, ghi chú, ghi chú nội bộ nếu `fulltext` |

---

<a id="u221"></a>

### U221 `ReviewForm.clean`
`submission/interfaces/forms/review.py:328-345` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| điểm mỗi hạng mục `score_<id>` | form | str hoặc `None` | `""`; `"-"`; `None`; điểm cụ thể |
| hạng mục bắt buộc của sự kiện | DB | — | đủ / thiếu điểm |

**Output**: dữ liệu đã làm sạch

| Điều kiện | Kết quả |
|---|---|
| Điểm `"-"` | Đổi thành `""` |
| Thiếu điểm bắt buộc (chỉ tính điểm cụ thể) | Lỗi chung của form |
| Còn lại | Không thêm lỗi |

---

<a id="u222"></a>

### U222 `validate_resource_link_xor_file`
`submission/validators/resource.py:8-14` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `link` | tham số | str hoặc rỗng | rỗng; có |
| `resource` | tham số | file hoặc rỗng | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có cả hai | `ValidationError` "Please either provide a link or upload a file, you cannot do both!" |
| Không có cả hai | `ValidationError` "Please provide a link or upload a file!" |
| Đúng một | `None` |

---

<a id="u223"></a>

### U223 `validate_unique_track_name`
`submission/validators/track.py:8-19` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `track` | tham số | `Track` | chưa có sự kiện; chưa có tên; đủ |
| track khác của sự kiện | DB | list | có / không có tên trùng (so chuỗi hiển thị) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Chưa có sự kiện hoặc tên | `None` |
| Trùng tên với track khác | `ValidationError` `{"name": "You already have a track by this name!"}` |
| Còn lại | `None` |

---

<a id="u224"></a>

### U224 `is_agenda_visible`
`agenda/rules.py:38-46` · hàm (predicate quyền) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` hoặc `None` | không được dùng |
| `event` | tham số | đối tượng có thuộc tính `event` | `event.event` rỗng; có sự kiện |
| `event.is_public` | DB | bool | True; False |
| cờ `show_schedule` | cấu hình | bool | True; False |
| `event.current_schedule` | DB | `Schedule` hoặc `None` | có lịch đã phát hành; `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event.event` rỗng | `False` |
| Sự kiện không công khai | `False` |
| Cờ `show_schedule` tắt | `False` |
| Chưa có lịch phát hành | `False` |
| Còn lại (công khai, bật cờ, có lịch) | `True` |

**Tùy chọn**
- Mục đích: quyết định trang lịch công khai có được hiển thị không.
- Ghi chú: cả bốn điều kiện nằm trong một biểu thức `and`, nên coverage.py không ghi nhận nhánh (xem báo cáo C2).

---

<a id="u225"></a>

### U225 `ScheduleMixin.get_object`
`agenda/views/schedule.py:59-72` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.version` | self (từ URL) | str hoặc rỗng | rỗng; khớp một lịch (không phân biệt hoa thường); không khớp |
| `request.event.schedules` | DB | các lịch của sự kiện | — |
| `request.event.current_schedule` | DB | `Schedule` hoặc `None` | có; `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `version` và tìm thấy lịch có phiên bản khớp | Lịch đó |
| `version` rỗng, không tìm thấy, hoặc truy vấn lỗi | Lịch hiện tại của sự kiện |
| Không có lịch nào theo hai cách trên | `None` |
| Trả về một lịch | Thuộc tính `event` của lịch được gán bằng `request.event` |

---

<a id="u226"></a>

### U226 `TiebreakerOrderingFilter.get_ordering`
`api/filters/ordering.py:11-18` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số sắp xếp | request (`?ordering=`) | list tên trường | rỗng; không chứa khóa chính; có chứa khóa chính (`pk`, tên hoặc `attname` của trường khóa chính, có thể có dấu `-`) |
| `queryset.model` | tham số | model Django | xác định tên trường khóa chính |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Danh sách đã chứa khóa chính (bỏ qua dấu `-`) | Giữ nguyên danh sách |
| Rỗng hoặc chưa có khóa chính | Danh sách + `"pk"` ở cuối |

---

<a id="u227"></a>

### U227 `InfoStep.get_form_initial`
`cfp/flow/steps.py:65-75` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `?submission_type=` | request (GET) | str | không có; `"<số>"` hoặc `"<số>-<chữ>"`; không bắt đầu bằng số |
| `?track=` | request (GET) | str | tương tự |
| loại bài, track theo pk | DB | đối tượng hoặc không có | thuộc sự kiện hiện tại; thuộc sự kiện khác; không tồn tại |

**Output** (dict giá trị ban đầu của form, xét riêng từng tham số)

| Điều kiện | Kết quả |
|---|---|
| Tham số không có | Không thêm khóa |
| Phần trước dấu `-` không đổi được sang số nguyên | Không thêm khóa, không báo lỗi |
| Tìm được đối tượng cùng sự kiện có pk đó | Thêm khóa `submission_type` / `track` với đối tượng đó |
| Không tìm được (pk không tồn tại hoặc thuộc sự kiện khác) | Không thêm khóa |

---

<a id="u228"></a>

### U228 `AvailabilitiesField._parse_availabilities_json`
`common/forms/fields.py:574-598` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `jsonavailabilities` | tham số | str | JSON không hợp lệ; JSON gốc không phải object; object không có `availabilities` hoặc `availabilities` không phải mảng; object có `availabilities` là mảng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không phải JSON hợp lệ | `ValidationError` mã `invalid_json` |
| Gốc không phải object | `ValidationError` mã `invalid_format` ("Should be object, but is …") |
| `availabilities` thiếu hoặc không phải mảng | `ValidationError` mã `invalid_format` ("`availabilities` should be a list, but is …") |
| Hợp lệ | Danh sách `availabilities` (có thể rỗng) |

---

<a id="u229"></a>

### U229 `JsonSubfieldMixin._apply_json_subfields`
`common/forms/mixins.py:58-67` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `Meta.json_fields` | self | dict tên trường → tên trường JSON | — |
| `self.cleaned_data` | self | dict | có / không có trường con |
| trường JSON trên `instance` | self | dict hoặc rỗng | rỗng; có dữ liệu |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trường con không có trong `cleaned_data` | Bỏ qua |
| Trường con có trong `cleaned_data` | Ghi giá trị vào khóa tương ứng của trường JSON trên `instance` (tạo dict mới nếu đang rỗng) |
| Luôn luôn | Trả về tập tên các trường JSON đã bị ghi (rỗng nếu không có) |

---

<a id="u230"></a>

### U230 `TablePreferencesForm._is_configurable`
`common/forms/tables.py:92-99` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name` | tham số | str | thuộc danh sách cột miễn trừ của bảng; `"code"`; tên khác |
| `column` | tham số | cột | có / không đánh dấu `exclude_from_export`; có / không đánh dấu `export_only` |
| `self.export` | self | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cột thuộc danh sách miễn trừ | `False` |
| `export` = True | `True` khi cột không bị loại khỏi xuất và không phải `code`; ngược lại `False` |
| `export` = False | `True` khi cột không phải cột chỉ dùng để xuất; ngược lại `False` |

---

<a id="u231"></a>

### U231 `settings_keys`
`common/log.py:96-106` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `forms` | tham số | các lớp form | không có form; form có / không có `Meta.json_fields`; có / không có `Meta.hierarkey_fields` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có form | `[]` |
| Mỗi cặp `tên → đường_dẫn` trong `json_fields` | Thêm `"<đường_dẫn>.<tên>"` |
| Mỗi tên trong `hierarkey_fields` | Thêm `"settings.<tên>"` |
| Luôn luôn | Giữ thứ tự: theo form, trong mỗi form các khóa JSON trước, khóa `settings` sau |

---

<a id="u232"></a>

### U232 `drop_sensitive_keys`
`common/models/mixins.py:29-36` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | bất kỳ | không phải dict (kể cả list); dict rỗng; dict có khóa nhạy cảm (theo `is_sensitive_key`); dict lồng nhau |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không phải dict | Trả nguyên `data` (list không được lọc bên trong) |
| Dict | Dict mới bỏ mọi khóa nhạy cảm; giá trị là dict được lọc đệ quy |

---

<a id="u233"></a>

### U233 `PretalxTable.export_columns`
`common/tables/table.py:240-247` · thuộc tính (cached) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các cột | self | list | cột có `exclude_from_export`; cột tên `pk` / `actions` / `code`; cột khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | List cột theo thứ tự gốc, bỏ cột bị loại khỏi xuất và cột `pk`, `actions`, `code` |

---

<a id="u234"></a>

### U234 `PretalxTable.current_ordering`
`common/tables/table.py:361-371` · thuộc tính · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.order_by` | self | tuple chuỗi | rỗng; có trường tăng dần; có trường `-` giảm dần |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `[]` |
| Mỗi trường có `-` | `{"column": tên không có "-", "direction": "desc"}` |
| Mỗi trường không có `-` | `{"column": tên, "direction": "asc"}` |

---

<a id="u235"></a>

### U235 `task_generate_thumbnails`
`common/tasks.py:33-51` · hàm (tác vụ nền) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `model`, `pk`, `field` | tham số | str, int, str | trỏ tới ảnh có / không có |
| tạo ảnh thu nhỏ cho mỗi kích thước | — | — | thành công; lỗi `OSError` / `SyntaxError` / `ValueError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm được ảnh | Không làm gì |
| Còn lại | Tạo ảnh thu nhỏ cho mọi kích thước |
| Một kích thước lỗi | Ghi log kích thước đó, tiếp tục kích thước sau |

---

<a id="u236"></a>

### U236 `times`
`common/templatetags/times.py:10-20` · hàm (filter template) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | bất kỳ | `None`; `1` / `"1"`; `2` / `"2"`; giá trị khác (0, 3, …) |

**Output** (đã dịch)

| Điều kiện | Kết quả |
|---|---|
| `None` | `""` |
| `"1"` | "once" |
| `"2"` | "twice" |
| Còn lại | "<giá trị> times" |

---

<a id="u237"></a>

### U237 `detect_markdown`
`common/text/diff.py:32-36` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | bất kỳ | rỗng / `None`; không phải chuỗi; chuỗi có dấu hiệu Markdown (tiêu đề, danh sách, liên kết, nhấn mạnh, …); chuỗi thường |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng hoặc không phải chuỗi | `False` |
| Có ít nhất một dấu hiệu Markdown | `True` |
| Còn lại | `False` |

---

<a id="u238"></a>

### U238 `CRUDView.get_success_url`
`common/views/generic.py:455-460` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.next_url` | self (request) | str hoặc rỗng | có; rỗng |
| `self.action` | self | str | `delete`; khác |
| `self.detail_is_update` | self | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `next_url` | `next_url` |
| `delete`, hoặc `detail_is_update` | URL trang danh sách |
| Còn lại | URL trang chi tiết của đối tượng |

---

<a id="u239"></a>

### U239 `GenericVerifyView.render_result`
`common/views/verification.py:131-138` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` hoặc rỗng | có; rỗng |
| `kind` | tham số | str | `KIND_CHANGE` (đổi email); khác |
| `error` | tham số | str hoặc rỗng | có lỗi; không |

**Output**: trang kết quả với ngữ cảnh `error`, `kind`, `target_email`

| Điều kiện | Kết quả |
|---|---|
| Không có người dùng, hoặc có lỗi | `target_email` = `None` |
| Đổi email | `target_email` = email đang chờ xác nhận |
| Khác | `target_email` = email hiện tại |

---

<a id="u240"></a>

### U240 `build_session_mail_task_data`
`mail/domain/compose.py:37-51` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template` | tham số | `MailTemplate` | — |
| `recipient_contexts` | tham số | list dict | rỗng; mỗi phần tử có `speaker`, có / không có `submission`, `slot` |
| `skip_queue` | tham số | bool | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `{"template_id", "recipients", "skip_queue"}` |
| Mỗi ngữ cảnh | Phần tử `{"speaker_id"}`; thêm `submission_id` / `slot_id` nếu có bài / slot |

---

<a id="u241"></a>

### U241 `MailContext.render_placeholder`
`mail/domain/context.py:54-67` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `placeholder` | tham số | placeholder | đã có trong cache; chưa |
| kết quả render | — | — | thành công; `FieldFetchBlocked` / `DatabaseError`; lỗi khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đã có trong cache | Giá trị đã cache |
| Render thành công | Giá trị; lưu vào cache |
| `FieldFetchBlocked` / `DatabaseError` | Ném lại nguyên lỗi |
| Lỗi khác | `MailPlaceholderError` "Placeholder '<id>' raised <Loại lỗi>: <thông điệp>" |

---

<a id="u242"></a>

### U242 `_validate_safe_extra_context`
`mail/domain/context.py:124-139` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `safe_extra_context` | tham số | dict hoặc rỗng | rỗng / `None`; mọi giá trị là `SafeString`, `EmailAlternativeString`, `UrlString`, int, float, `Decimal`; có giá trị kiểu khác (ví dụ str thường) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng | Không lỗi |
| Mọi giá trị thuộc kiểu cho phép | Không lỗi |
| Có giá trị kiểu khác | `TypeError` "safe_extra_context['<khóa>'] must be a SafeString … got '<kiểu>'. …" |

---

<a id="u243"></a>

### U243 `mail_backend_for_event`
`mail/domain/smtp.py:39-57` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| cài đặt mail của sự kiện | DB | dict | `smtp_use_custom` True / False; host, port, tài khoản, mật khẩu, TLS, SSL |
| `force_custom` | tham số | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `smtp_use_custom` hoặc `force_custom` | `CustomSMTPBackend` với thông số của sự kiện; timeout 10 giây nếu `force_custom`, ngược lại 600 giây |
| Còn lại | Backend mặc định toàn hệ thống |

---

<a id="u244"></a>

### U244 `MailTemplateForm.__init__`
`mail/interfaces/forms/template.py:19-29` · phương thức (khởi tạo) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số hoặc thuộc tính lớp | `Event` hoặc rỗng | có; không |
| mẫu thư (`instance`) | tham số | `MailTemplate` | đã gắn sự kiện; chưa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | `TypeError("MailTemplateForm requires `event`")` |
| Còn lại | Form dùng ngôn ngữ của sự kiện; `subject` và `text` bắt buộc |
| Mẫu chưa gắn sự kiện | Gắn sự kiện vào mẫu |

---

<a id="u245"></a>

### U245 `task_create_mails_for_template`
`mail/tasks.py:147-177` · hàm (tác vụ nền) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template_id` | tham số | int | mẫu có thật |
| `recipients` | tham số | list dict | như U012 |
| `skip_queue` | tham số | bool | True; False |
| gửi từng thư | — | — | thành công; lỗi |

**Output**: dict `{count, render_failures, skip_queue}`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tạo thư nháp (U012) trong phạm vi sự kiện, có cập nhật tiến độ; `count` = số thư đã lưu |
| `skip_queue` | Gửi ngay từng thư; thư lỗi được ghi log, không dừng các thư khác |

---

<a id="u246"></a>

### U246 `SubmissionValuesMixin.get_filter_options`
`orga/tables/submission.py:177-183` · phương thức lớp · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `user` | tham số | `User` hoặc rỗng | rỗng / chưa lưu; chỉ là người review; có vai trò khác |

**Output**: dict tùy chọn bộ lọc

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tùy chọn của lớp cha + `can_view_speakers` |
| Người dùng đã lưu và chỉ là người review | Thêm `limit_tracks` = các track người đó được review |

---

<a id="u247"></a>

### U247 `ReviewTable.get_can_see_all_reviews`
`orga/tables/submission.py:711-715` · phương thức lớp · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` hoặc rỗng | — |
| `user` | tham số | `User` hoặc rỗng | rỗng; chưa lưu; có (có / không có quyền `list_all_review`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thiếu sự kiện, người dùng, hoặc người dùng chưa lưu | `False` |
| Còn lại | `True` nếu có quyền xem mọi review; ngược lại `False` |

---

<a id="u248"></a>

### U248 `get_field_label`
`orga/views/cfp.py:839-847` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `field_key` | tham số | str | có nhãn CfP định sẵn; là trường của model; không |
| `model` | tham số | lớp model | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có nhãn định sẵn | Nhãn đó |
| Là trường của model | Tên hiển thị của trường |
| Còn lại | Khóa đổi `_` thành khoảng trắng, viết hoa chữ đầu mỗi từ |

---

<a id="u249"></a>

### U249 `MailDetail.form_valid`
`orga/views/mails.py:329-348` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` (trường `form` trong dữ liệu) | request | str | `send`; khác / không có (`save`) |
| lỗi cấu hình gửi thư | môi trường | list | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lưu thư (gắn sự kiện) |
| `send`, có lỗi cấu hình | Thông báo từng lỗi; chuyển hướng tới trang thành công, không gửi |
| `send`, không lỗi | Gửi thư (U096); "The email has been sent."; kết quả của lớp cha |
| `save` | "The email has been saved. When you send it, the updated text will be used."; kết quả của lớp cha |

---

<a id="u250"></a>

### U250 `Anonymise.form_valid`
`orga/views/submission.py:888-897` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài đã ẩn danh | DB | bool | True; False |
| `action` | request (POST) | str | `next`; khác / thiếu (`save`) |
| bài tiếp theo chưa ẩn danh | DB | `Submission` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lưu form; thông báo "The anonymisation has been updated." (đã ẩn danh) hoặc "This proposal is now marked as anonymised." (chưa) |
| `next` và có bài tiếp theo | Chuyển hướng tới trang ẩn danh của bài tiếp theo |
| Còn lại | Chuyển hướng tới trang ẩn danh của bài hiện tại |

---

<a id="u251"></a>

### U251 `is_only_reviewer`
`person/rules.py:28-35` · predicate · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | `None`; vô danh; đã đăng nhập |
| `obj` | tham số | đối tượng có `event` | — |
| quyền trong sự kiện | DB | set | có / không `is_reviewer`; có / không `can_change_submissions` |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Không có người dùng hoặc vô danh | `False` |
| Có `is_reviewer` và không có `can_change_submissions` | `True` |
| Còn lại | `False` |

---

<a id="u252"></a>

### U252 `is_deletable_speaker_profile`
`person/rules.py:44-55` · predicate · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | bất kỳ | không phải `SpeakerProfile`; hồ sơ không do ban tổ chức quản lý; hồ sơ do ban tổ chức quản lý |
| số bài đã đếm sẵn | obj | int hoặc thiếu | thiếu; 0; > 0 |
| bài của hồ sơ | DB | — | có; không |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Không phải hồ sơ diễn giả, hoặc không do ban tổ chức quản lý | `False` |
| Có số bài đếm sẵn | `True` khi bằng 0 |
| Còn lại | `True` khi không có bài nào |

---

<a id="u253"></a>

### U253 `Availability.union`
`schedule/models/availability.py:143-161` · classmethod · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `availabilities` | tham số | iterable `Availability` | rỗng; 1 khoảng; nhiều khoảng (chồng / chạm / tách rời) |

**Output**: list `Availability` sắp theo giờ bắt đầu

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `[]` |
| Còn lại | Các khoảng chồng nhau được gộp; khoảng tách rời giữ riêng |

---

<a id="u254"></a>

### U254 `set_pending_state`
`submission/domain/submission.py:407-419` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | trạng thái chờ cũ thuộc / không thuộc nhóm được chấp nhận |
| `new_state` | tham số | str hoặc `None` | bằng trạng thái hiện tại; thuộc nhóm được chấp nhận; khác / `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `new_state` bằng trạng thái hiện tại | `SubmissionError` "A proposal's pending state cannot be the same as its current state." |
| Còn lại | Lưu trạng thái chờ mới |
| — Trạng thái chờ cũ hoặc mới thuộc nhóm được chấp nhận | Đồng bộ slot |

---

<a id="u255"></a>

### U255 `SubmissionCard.draw`
`submission/interfaces/cards.py:107-162` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài | self | `Submission` | có / không có tóm tắt; có / không có ghi chú |

**Output**: nội dung vẽ lên canvas PDF

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Khung thẻ; tên loại bài (xoay 90°); mã QR tới lịch nhanh của bài; tiêu đề (≤ 200 ký tự); tên diễn giả cách nhau dấu phẩy; "<thời lượng> minutes, #<mã>, <ngôn ngữ>, <trạng thái>" |
| Có tóm tắt | Thêm tóm tắt (≤ 140 ký tự) |
| Có ghi chú | Thêm ghi chú (≤ 140 ký tự) |

---

<a id="u256"></a>

### U256 `_build_datetime`
`submission/interfaces/forms/question.py:193-210` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question.min_datetime`, `question.max_datetime` | tham số | datetime hoặc `None` | có; không (từng cái) |
| `initial` | tham số | str ISO hoặc rỗng | rỗng; có |

**Output**: `DateTimeField`

| Điều kiện | Kết quả |
|---|---|
| Có `min_datetime` | Widget có `min` (ISO) và trường có validator giới hạn dưới |
| Có `max_datetime` | Widget có `max` (ISO) và trường có validator giới hạn trên |
| Có `initial` | Giá trị đầu chuyển sang múi giờ sự kiện |
| Không | Giá trị đầu `None` |

---

<a id="u257"></a>

### U257 `version_prefix`
`agenda/views/widget.py:65-71` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `version` | tham số | str hoặc `None` | rỗng; có giá trị |
| `request.event.current_schedule` | DB | `Schedule` hoặc `None` | có; `None` |
| `event` | tham số | — | không được dùng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `version` rỗng và có lịch hiện tại | Phiên bản của lịch hiện tại |
| Còn lại | `version` như truyền vào (có thể là `None`) |

**Tùy chọn**
- Mục đích: tạo tiền tố khóa cache, để cache tự hết hiệu lực khi phát hành lịch mới.

---

<a id="u258"></a>

### U258 `AnswerCreateSerializer.__init__`
`api/serializers/question.py:338-353` · phương thức (khởi tạo) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `context["request"]` | tham số (context) | request hoặc không có | không có request; có request nhưng không có sự kiện; có request và sự kiện |
| `request.user` | request | `User` | quyết định câu hỏi nào được xem |

**Output** (thay đổi trạng thái serializer)

| Điều kiện | Kết quả |
|---|---|
| Không có request, hoặc request không có sự kiện | Giữ nguyên tập lựa chọn mặc định |
| Có request và sự kiện | Giới hạn lựa chọn: `question` là các câu hỏi người dùng được xem; `submission` là bài của sự kiện; `person` là người nộp của sự kiện (kể cả người chưa có bài); `review` là review của sự kiện; `options` là lựa chọn thuộc câu hỏi của sự kiện |

---

<a id="u259"></a>

### U259 `TalkSlotOrgaSerializer.validate_description`
`api/serializers/schedule.py:136-141` · phương thức (validator) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str | mô tả mới |
| `self.instance` | self | `TalkSlot` hoặc `None` | `None` (đang tạo mới); slot chưa gắn bài; slot đã gắn bài |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đang sửa slot đã gắn bài | `ValidationError` "Description can only be edited if there is no submission associated with the slot. …" |
| Còn lại | Trả về `value` |

---

<a id="u260"></a>

### U260 `QuestionViewSet.icon`
`api/views/question.py:135-146` · phương thức (action) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu hỏi theo URL | DB | `Question` | — |
| `question.show_icon` | DB | bool | True; False |
| `question.icon` | DB | str | có trong bộ biểu tượng nền tảng; không có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `show_icon` = False, hoặc biểu tượng không có trong bộ biểu tượng | HTTP 404 |
| Còn lại | HTTP 200, nội dung SVG của biểu tượng, `Content-Type: image/svg+xml` |

---

<a id="u261"></a>

### U261 `RoomViewSet.get_unversioned_serializer_class`
`api/views/room.py:62-65` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.method` | request | str | phương thức an toàn (GET, HEAD, OPTIONS); phương thức khác |
| quyền `update` trên phòng | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Phương thức không an toàn, hoặc có quyền `update` | `RoomOrgaSerializer` (đầy đủ trường) |
| Phương thức an toàn và không có quyền `update` | `RoomSerializer` (trường công khai) |

---

<a id="u262"></a>

### U262 `TemplateFlowStep.get_context_data`
`cfp/flow/base.py:113-126` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `kwargs` | tham số | dict | có / không có sẵn các khóa `step`, `event`, `prev_url`, `next_url`, `cfp_flow` |
| các bước CfP của sự kiện | cấu hình | list bước | mỗi bước áp dụng / không áp dụng được với request |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Khóa đã có trong `kwargs` | Giữ nguyên giá trị truyền vào |
| Khóa chưa có | `step` = bước hiện tại; `event` = sự kiện; `prev_url` / `next_url` = URL bước trước / sau; `cfp_flow` = danh sách các bước áp dụng được với request |

**Tùy chọn**
- Ghi chú: URL bước trước và sau luôn được tính, kể cả khi đã truyền vào.

---

<a id="u263"></a>

### U263 `ProfileView.profile_form`
`cfp/views/user.py:101-115` · thuộc tính (cached, đưa vào context) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form được gửi là `profile` | request (POST) | bool | có; không |
| `self.can_edit_speaker` | self | bool | được sửa hồ sơ; không |
| hồ sơ diễn giả của người dùng | DB | `SpeakerProfile` | — |
| cấu hình trường của bước `profile` | cấu hình | dict | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `SpeakerProfileForm` của hồ sơ diễn giả, không có trường email, dùng cấu hình trường của bước `profile` |
| Form `profile` được gửi | Form gắn dữ liệu POST và file |
| Form khác được gửi, hoặc là GET | Form không gắn dữ liệu |
| Không được sửa hồ sơ | Form ở chế độ chỉ đọc |

---

<a id="u264"></a>

### U264 `SubmissionConfirmView.dispatch`
`cfp/views/user.py:336-343` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user` | request | `User` | vô danh; đã đăng nhập |
| quyền `submission.is_speaker_submission` trên bài | DB | bool | là diễn giả của bài; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Người dùng vô danh | Chuyển hướng tới trang đăng nhập |
| Đã đăng nhập nhưng không phải diễn giả của bài | Trang lỗi xác nhận `user_submission_confirm_error.html` |
| Là diễn giả của bài | Xử lý tiếp như view thông thường |

---

<a id="u265"></a>

### U265 `SubmissionsEditView.signup_enabled`
`cfp/views/user.py:497-504` · thuộc tính (cached, đưa vào context) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| cờ `attendee_signup` | cấu hình | bool | True; False |
| `self.object.requires_signup` | DB | bool | True; False |
| `self.object.state` | DB | enum | thuộc nhóm đã chấp nhận (accepted, confirmed); trạng thái khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cờ tắt | Falsy |
| Bài không yêu cầu đăng ký | Falsy |
| Bài chưa được chấp nhận | Falsy |
| Cả ba điều kiện đúng | Truthy |

---

<a id="u266"></a>

### U266 `check_admin_email`
`common/checks.py:102-115` · hàm (Django system check) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | list hoặc `None` | rỗng (kiểm tra toàn hệ thống); có giá trị |
| `settings.ADMINS` | môi trường | list | rỗng; có địa chỉ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `app_configs` có giá trị | `[]` |
| `ADMINS` rỗng | Một thông báo mức INFO, mã `pretalx.I002`: "You have not admin contact address configured …" |
| Còn lại | `[]` |

---

<a id="u267"></a>

### U267 `check_pillow_webp`
`common/checks.py:246-266` · hàm (Django system check) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | list hoặc `None` | rỗng; có giá trị |
| Pillow hỗ trợ WebP | môi trường | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `app_configs` có giá trị | `[]` |
| Pillow không hỗ trợ WebP | Một WARNING `pretalx.W005` "Pillow is installed without WebP support; …", kèm gợi ý cài lại Pillow |
| Còn lại | `[]` |

---

<a id="u268"></a>

### U268 `PretalxAdminEmailHandler.emit`
`common/exceptions.py:110-114` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record` | tham số | `LogRecord` | không có `request`; có `request` với đường dẫn `/500`; đường dẫn khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có request và đường dẫn là `/500` | Không gửi email, trả `None` |
| Còn lại | Gửi email lỗi cho quản trị viên như handler mặc định |

---

<a id="u269"></a>

### U269 `CssField.has_changed`
`common/forms/fields.py:238-242` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.disabled` | self | bool | True; False |
| `data` | tham số | cặp (file tải lên, văn bản) | có file; không có file |
| `initial` | tham số | giá trị ban đầu | văn bản ban đầu giống / khác văn bản mới |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trường bị vô hiệu hóa | `False` |
| Có file tải lên | `True` |
| Không có file, văn bản khác văn bản ban đầu | `True` |
| Không có file, văn bản giống văn bản ban đầu | `False` |

---

<a id="u270"></a>

### U270 `DateTimeField.to_python`
`common/forms/fields.py:377-386` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str hoặc datetime | rỗng; ngày giờ hợp lệ; ngày giờ hợp lệ nhưng đổi sang UTC bị tràn (ví dụ năm 1 hoặc năm 9999 ở múi giờ lệch); chuỗi sai định dạng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `None` |
| Chuỗi sai định dạng | `ValidationError` (của trường datetime mặc định) |
| Đổi sang UTC bị tràn | `ValidationError` mã `invalid` |
| Hợp lệ | Đối tượng `datetime` |

---

<a id="u271"></a>

### U271 `add_attribute`
`common/forms/widgets.py:28-33` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `attrs` | tham số | dict hoặc `None` | `None`; dict không có `attr`; dict có `attr` rỗng; dict có `attr` khác rỗng (có thể có khoảng trắng thừa) |
| `attr` | tham số | str | tên thuộc tính HTML, ví dụ `class` |
| `css_class` | tham số | str | lớp cần thêm |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `attrs` = `None`, hoặc `attr` chưa có hay rỗng | Dict có `attrs[attr]` = `css_class` |
| `attr` đã có giá trị | `attrs[attr]` = giá trị cũ (bỏ khoảng trắng đầu cuối) + " " + `css_class` |
| Luôn luôn | Trả về dict (chính dict truyền vào nếu không phải `None`) |

---

<a id="u272"></a>

### U272 `Command.build_room`
`common/management/commands/create_test_event.py:134-144` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tên màu ngẫu nhiên | môi trường (Faker) | str | ví dụ `"DarkSlateBlue"`, `"Red"` |
| chữ số ngẫu nhiên | môi trường (Faker) | int | 0–9 |
| `self.event` | self | `Event` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tạo và trả về một phòng của sự kiện. Tên = tên màu tách theo chữ hoa, nối bằng khoảng trắng, + " Room" (ví dụ `"Dark Slate Blue Room"`); vị trí = chữ số ngẫu nhiên |

---

<a id="u273"></a>

### U273 `_score_prefix`
`common/receivers.py:29-33` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name` | tham số | str | bắt đầu `score_`; bắt đầu `independent_score_`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Bắt đầu `score_` | `"score_"` |
| Bắt đầu `independent_score_` | `"independent_score_"` |
| Còn lại | `None` |

---

<a id="u274"></a>

### U274 `generate_script_tag`
`common/templatetags/vite.py:27-33` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `path` | tham số | str | đường dẫn file JS |
| `attrs` | tham số | dict | rỗng; có thuộc tính |
| `VITE_DEV_MODE` | cấu hình | bool | True; False |
| `VITE_DEV_SERVER`, `STATIC_URL` | cấu hình | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `VITE_DEV_MODE` = True | `<script k="v" … src="<VITE_DEV_SERVER + path>"></script>` |
| False | `<script k="v" … src="<STATIC_URL + path>"></script>` |

---

<a id="u275"></a>

### U275 `get_database_info`
`common/update_check.py:35-46` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| kết nối CSDL | môi trường | — | đọc được loại và phiên bản; lỗi |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đọc được | `{"type": <loại>, "version": "<các phần nối bằng .>"}` |
| Lỗi | Ghi log debug; giá trị chưa đọc được giữ `"unknown"` |

---

<a id="u276"></a>

### U276 `error_view`
`common/views/errors.py:106-123` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `status_code` | tham số | int | 4031; 500; 400; 403; 404; giá trị khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| 4031 | Hàm xử lý lỗi CSRF |
| 500 | Hàm xử lý lỗi 500 |
| 400 / 403 / 404 | Hàm view gọi trang lỗi tương ứng với ngoại lệ `SuspiciousOperation` / `PermissionDenied` / `Http404` |
| Giá trị khác | `KeyError` |

---

<a id="u277"></a>

### U277 `OrgaTableMixin.get_queryset`
`common/views/generic.py:662-670` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.table_class.base_queryset` | lớp bảng | phương thức | không có; là bản mặc định của `PretalxTable`; được lớp bảng ghi đè |
| sự kiện, người dùng | request | — | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Lớp bảng ghi đè `base_queryset` | Queryset từ `base_queryset(event, user)` |
| Còn lại | Queryset của lớp cha |

---

<a id="u278"></a>

### U278 `ActionConfirmMixin.action_back_url`
`common/views/mixins.py:434-441` · thuộc tính · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `next` hợp lệ | request | str hoặc rỗng | có; không |
| tham số `back` | request | str hoặc rỗng | có; không |
| đường dẫn hiện tại | request | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `next` hợp lệ | URL `next` |
| Có `back` | Giá trị `back` |
| Còn lại | Đường dẫn hiện tại bỏ đoạn cuối (lên một cấp) |

---

<a id="u279"></a>

### U279 `ActionConfirmMixin.get_context_data`
`common/views/mixins.py:449-458` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `action_text`, `action_title`, `action_object_name` | self | giá trị hoặc hàm | là hàm; giá trị thường |
| `action_confirm_color`, `action_confirm_label` | self | str | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Thuộc tính là hàm | Ngữ cảnh nhận kết quả gọi hàm |
| Thuộc tính là giá trị | Ngữ cảnh nhận giá trị |
| Luôn luôn | `submit_buttons_extra` = [nút quay lại]; `submit_buttons` = [nút có màu và nhãn xác nhận] |

---

<a id="u280"></a>

### U280 `LargeResultSetPaginator.page`
`common/views/pagination.py:56-63` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `number` | tham số | int / str | không hợp lệ; 1; > 1 |
| `self.object_list` | self | QuerySet / list | số phần tử từ vị trí trang: 0; ≤ `per_page`; > `per_page` |
| `self.per_page` | self | int | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Số trang không hợp lệ | Ngoại lệ của `validate_number` |
| Trang > 1 không có phần tử | `EmptyPage` |
| Còn lại | Trang chứa tối đa `per_page` phần tử; `has_next` = True khi còn phần tử sau trang |

---

<a id="u281"></a>

### U281 `_is_samesite_referer`
`common/views/redirect.py:17-28` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| header `Referer` | request | str | không có; thiếu scheme hoặc host; cùng scheme và host với request; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có Referer | `False` |
| Referer thiếu scheme hoặc host | `False` |
| Scheme và host trùng request | `True` |
| Còn lại | `False` |

---

<a id="u282"></a>

### U282 `EventWizardOrganiserForm.submitted_organiser`
`event/interfaces/forms/event.py:503-512` · thuộc tính · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| trạng thái form | self | — | chưa gửi (unbound); đã gửi |
| giá trị `organiser` gửi lên | request (dữ liệu form) | str | id tổ chức hợp lệ trong lựa chọn; không hợp lệ / rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form chưa gửi | `None` |
| Giá trị hợp lệ | Đối tượng `Organiser` |
| Không hợp lệ | `None` |

---

<a id="u283"></a>

### U283 `can_change_any_organiser_settings`
`event/rules.py:66-70` · hàm (predicate) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user.is_administrator` | tham số | bool | True; False |
| nhóm của người dùng | DB | list `Team` | rỗng; không nhóm nào có quyền sửa cài đặt tổ chức; có ít nhất một |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Quản trị viên | `True` |
| Có nhóm có quyền sửa cài đặt tổ chức | `True` |
| Còn lại | `False` |

---

<a id="u284"></a>

### U284 `render_to_mail`
`mail/domain/render.py:61-102` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `subject_template`, `text_template` | tham số | chuỗi / chuỗi đa ngôn ngữ | placeholder hợp lệ; placeholder không có trong ngữ cảnh |
| `event` | tham số | `Event` hoặc `None` | — |
| `locale` | tham số | str hoặc `None` | — |
| `safe_extra_context`, `context_kwargs` | tham số | dict hoặc `None` | — |

**Output**: `QueuedMail` chưa lưu

| Điều kiện | Kết quả |
|---|---|
| Placeholder không thể điền | `SendMailException` "Experienced KeyError when rendering email text: …" |
| Còn lại | Thư có `event`, `locale`; tiêu đề đã điền và cắt ngắn; nội dung thuần đã điền; nội dung HTML; chưa có người nhận |

---

<a id="u285"></a>

### U285 `MailSettingsForm.__init__`
`mail/interfaces/forms/config.py:86-90` · phương thức (khởi tạo) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| mật khẩu SMTP đã lưu | DB (giá trị đầu) | str hoặc rỗng | rỗng; có |

**Output** (trạng thái form)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `stored_password` = mật khẩu đã lưu hoặc `""` |
| Có mật khẩu | Ô mật khẩu hiển thị chuỗi giữ chỗ thay vì mật khẩu thật |
| Không có | Ô mật khẩu giữ nguyên |

---

<a id="u286"></a>

### U286 `SubmissionValuesMixin._anonymisable`
`orga/tables/submission.py:131-134` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.can_view_speakers` | self | bool | True; False |
| `record.is_anonymised` | DB | bool | True; False |
| `attribute` | tham số | str | tên thuộc tính |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không được xem diễn giả và bài đã ẩn danh | Giá trị đã ẩn danh của thuộc tính |
| Còn lại | Giá trị thật của thuộc tính |

---

<a id="u287"></a>

### U287 `TestMailView.post`
`orga/views/admin.py:69-106` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `ADMINS` | cấu hình | list email | rỗng; có |
| gửi thư | môi trường | — | thành công; `OSError` / `SMTPException` |

**Output**: chuyển hướng tới bảng điều khiển quản trị, kèm thông báo

| Điều kiện | Kết quả |
|---|---|
| Không có email quản trị | Lỗi "No administrator email addresses are configured. …"; không gửi |
| Gửi được | Thư thử "pretalx test email" tới mọi email quản trị; thông báo "Test email sent successfully to: <ds email>" |
| Gửi lỗi | Thông báo "Failed to send test email: <lỗi>" |

---

<a id="u288"></a>

### U288 `VerifyView.get_success_url`
`orga/views/auth.py:83-87` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | trùng người đang đăng nhập; khác |
| `verification_next` | phiên | str hoặc không có | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trùng người đăng nhập, có `verification_next` | Giá trị đó (và xóa khỏi phiên) |
| Trùng người đăng nhập, không có | URL danh sách sự kiện |
| Khác người | URL đăng nhập, sau khi đăng nhập về danh sách sự kiện |

---

<a id="u289"></a>

### U289 `QuestionView.get_generic_title`
`orga/views/cfp.py:279-287` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | `Question` hoặc `None` | có; `None` |
| `self.action` | self | str | `create`; khác |

**Output** (đã dịch)

| Điều kiện | Kết quả |
|---|---|
| Có `instance` | "Custom field “<câu hỏi>”" |
| `create` | "New custom field" |
| Còn lại | "Custom fields" |

---

<a id="u290"></a>

### U290 `TeamMemberDelete.post`
`orga/views/organiser.py:289-304` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| nhóm, thành viên | self | — | — |
| kiểm tra quyền sau khi xóa (U024) | DB | — | ổn; có cảnh báo; lỗi chặn (`ValidationError`) |
| lỗi CSDL | DB | — | `IntegrityError` |

**Output**: chuyển hướng tới URL quay lại

| Điều kiện | Kết quả |
|---|---|
| Lỗi `ValidationError` / `IntegrityError` | Hoàn tác; thông báo lỗi |
| Thành công | Thành viên bị gỡ khỏi nhóm; "The member was removed from the team."; mỗi cảnh báo quyền thành một thông báo cảnh báo |

---

<a id="u291"></a>

### U291 `OrganiserDetail.get_context_data`
`orga/views/organiser.py:336-343` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| người dùng là quản trị viên | request | bool | True; False |
| `request.organiser` | request | `Organiser` hoặc rỗng | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Quản trị viên và có tổ chức | `submit_buttons_extra` = [liên kết xóa tổ chức] |
| Luôn luôn | `submit_buttons` = [nút lưu mặc định] |

---

<a id="u292"></a>

### U292 `ReviewSubmission.qform`
`orga/views/review.py:620-631` · thuộc tính (cached) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| phương thức request | request | str | `POST`; khác |
| `self.object`, `self.read_only` | self | review, bool | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Form câu hỏi đối tượng `reviewer` của sự kiện, gắn người dùng, review hiện tại, chế độ chỉ đọc |
| POST | Gắn dữ liệu và file POST |
| Khác | Không gắn dữ liệu |

---

<a id="u293"></a>

### U293 `ReviewAssignment.form_type`
`orga/views/review.py:822-827` · thuộc tính (cached) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `direction` | request (GET) | str | thiếu / rỗng; `reviewer`; `submission`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `reviewer` / `submission` | Giá trị đó |
| Còn lại | `"reviewer"` |

---

<a id="u294"></a>

### U294 `RoomHide.perform_action`
`orga/views/schedule.py:550-558` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| phòng | self | `Room` | đang được dùng trong lịch; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đang được dùng | Thông báo lỗi "phòng đang được dùng"; phòng không đổi |
| Còn lại | Ẩn phòng (ghi nhật ký người thực hiện); "The room has been hidden." |

---

<a id="u295"></a>

### U295 `SpeakerCreate.form_valid`
`orga/views/speaker.py:81-91` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| form có dữ liệu diễn giả | form | bool | có; không |
| tạo diễn giả | — | — | thành công; `SendMailException` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có dữ liệu | Chuyển hướng tới danh sách diễn giả, không tạo |
| Gửi thư lỗi | Hoàn tác; lỗi chung trên form; hiển thị lại form |
| Thành công | "The speaker has been created."; chuyển hướng tới trang diễn giả mới |

---

<a id="u296"></a>

### U296 `SubmissionDelete.action_text`
`orga/views/submission.py:336-346` · thuộc tính · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| slot của bài trong lịch hiện tại | DB | QuerySet hoặc `None` | `None`; rỗng; có |

**Output** (đã dịch)

| Điều kiện | Kết quả |
|---|---|
| Có slot | "This session is part of the current schedule. All its schedule slots will also be deleted. You may want to set it to the "withdrawn" state instead." |
| Còn lại | Cảnh báo xóa mặc định |

---

<a id="u297"></a>

### U297 `SubmissionSpeakersReorder.post`
`orga/views/submission.py:420-431` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `order` | request (POST) | str (id vai trò, cách nhau bởi dấu phẩy) | rỗng / thiếu; hợp lệ; không hợp lệ (gây `ValueError`) |

**Output**: `HttpResponse`

| Điều kiện | Kết quả |
|---|---|
| `order` rỗng | 400 |
| Sắp xếp lỗi (`ValueError`) | 400 |
| Còn lại | Sắp lại thứ tự diễn giả của bài (ghi nhận người thực hiện, phía ban tổ chức); 204 |

---

<a id="u298"></a>

### U298 `set_verification_state`
`person/domain/verification.py:304-321` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | trạng thái hiện tại bằng / khác `state` |
| `state` | tham số | `EmailVerificationState` | `VERIFIED`; `UNVERIFIED`; khác |
| `actor` | tham số | `User` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `state` không phải `VERIFIED` / `UNVERIFIED` | `ValueError` |
| Trạng thái không đổi | `None`, không làm gì |
| Còn lại | Lưu trạng thái mới; ghi nhật ký `pretalx.user.email.verification.set` |

---

<a id="u299"></a>

### U299 `UserForm._increment_rate_limit`
`person/interfaces/forms/auth.py:348-353` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.ratelimit_key` | self | str hoặc rỗng | rỗng; có |
| bộ đếm trong cache | cache | int | chưa có; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có khóa | Không làm gì |
| Bộ đếm chưa có | Đặt bộ đếm = 1, hết hạn theo cửa sổ giới hạn đăng nhập |
| Còn lại | Tăng bộ đếm thêm 1 |

---

<a id="u300"></a>

### U300 `UserForm._clean_register`
`person/interfaces/forms/auth.py:377-397` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `register_password`, `register_password_repeat` | form | str | khớp; khác |
| `register_email` | form | str | chưa dùng; đã có tài khoản |

**Output**: dữ liệu (các lỗi gắn vào form, có thể đồng thời)

| Điều kiện | Kết quả |
|---|---|
| Mật khẩu khác nhau | Lỗi "mật khẩu không khớp" ở `register_password_repeat` |
| Email đã có tài khoản | Tăng bộ đếm giới hạn tần suất; lỗi "We already have a user with that email address…" ở `register_email` |

---

<a id="u301"></a>

### U301 `SpeakerAvailabilityForm.save`
`person/interfaces/forms/profile.py:200-209` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| dữ liệu đã làm sạch | form | dict | chưa có / rỗng; có |
| trường `availabilities` | form | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có dữ liệu hoặc không có trường | `None` |
| Còn lại | Lưu lịch rảnh cho diễn giả; trả diễn giả |

---

<a id="u302"></a>

### U302 `get_full_notifications`
`schedule/domain/notifications.py:37-48` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `speaker` | tham số | `SpeakerProfile` hoặc `None` | `None`; có |
| lịch hiện tại của `event` | DB | `Schedule` hoặc `None` | không có; có |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Không có lịch hiện tại hoặc không có diễn giả | `{"create": [], "update": []}` |
| Còn lại | `{"create": slot của lịch hiện tại có diễn giả này, "update": []}` |

---

<a id="u303"></a>

### U303 `TalkSlot.signup_status`
`schedule/models/slot.py:200-206` · thuộc tính (cached) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giá trị annotate | self | str hoặc thiếu | có; thiếu |
| bài của slot | DB | — | có; không |

**Output**: str hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| Có giá trị annotate | Giá trị đó |
| Không có bài | `None` |
| Còn lại | Trạng thái đăng ký của bài |

---

<a id="u304"></a>

### U304 `redeem_access_code`
`submission/domain/access_code.py:23-36` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `access_code` | tham số | `SubmitterAccessCode` | còn trong DB và còn lượt; hết lượt / hết hạn; đã bị xóa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không còn trong DB hoặc không còn hợp lệ | `SubmissionError` "This access code can no longer be used." |
| Còn lại | Số lần dùng tăng 1 (khóa dòng, cập nhật nguyên tử); đối tượng truyền vào được làm mới |

---

<a id="u305"></a>

### U305 `submission_state_facets`
`submission/domain/queries/submission.py:196-215` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `usable_states` | tham số | list hoặc `None` | `None` / rỗng; có |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `{<trạng thái>: số bài, "pending_state__<trạng thái>": số bài có trạng thái chờ đó}` |
| Có `usable_states` | Chỉ đếm bài có trạng thái trong danh sách (cả hai nhóm) |

---

<a id="u306"></a>

### U306 `SubmitterAccessCodeForm.__init__`
`submission/interfaces/forms/access_code.py:17-30` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | kwargs | mã hoặc `None` | không có (mã mới); có |
| `event` | tham số | `Event` | có / không có track hoạt động |

**Output**: form

| Điều kiện | Kết quả |
|---|---|
| Mã mới | Giá trị đầu của `code` là mã ngẫu nhiên |
| Luôn luôn | `submission_types` chỉ chọn trong sự kiện |
| Có track hoạt động | `tracks` chỉ chọn trong sự kiện |
| Không | Không có trường `tracks` |

---

<a id="u307"></a>

### U307 `_build_boolean`
`submission/interfaces/forms/question.py:70-78` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question.required` | tham số | bool | True; False |
| `initial` | tham số | str hoặc rỗng | rỗng; `"True"`; khác |
| `question.default_answer` | tham số | — | rỗng; có |

**Output**: `BooleanField`

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi bắt buộc | Ô đánh dấu có thuộc tính `required` |
| Có `initial` | Giá trị đầu = (`initial == "True"`) |
| Không | Giá trị đầu = có câu trả lời mặc định hay không |

---

<a id="u308"></a>

### U308 `ReviewScoreCategory.clean`
`submission/models/review.py:60-65` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `is_independent` | self | bool | True; False |
| hạng mục đã lưu | self | bool | mới; đã lưu |
| hạng mục không độc lập khác | DB | — | còn; không còn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Độc lập, đã lưu, không còn hạng mục không độc lập khác | `ValidationError` |
| Còn lại | `None` |

---

<a id="u309"></a>

### U309 `Submission.integer_uuid`
`submission/models/submission.py:507-529` · thuộc tính (cached) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `code` | DB | str | rỗng; chỉ ký tự trong bảng (bảng mã + `1,2,4,5,6,0`); có ký tự ngoài bảng |

**Output**: int

| Điều kiện | Kết quả |
|---|---|
| Mã rỗng | `0` |
| Có ký tự ngoài bảng | `KeyError` |
| Còn lại | Giá trị của mã đọc như số theo cơ số = độ dài bảng (trái sang phải) |

---

<a id="u310"></a>

### U310 `validate_speakers_within_limit`
`submission/validators/speaker.py:11-35` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `max_speakers` của CfP | DB | int hoặc `None` | `None` (dùng mặc định); có |
| `current`, `pending`, `additional` | tham số | int | tổng < giới hạn; = giới hạn; > giới hạn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tổng > giới hạn | `ValidationError` "This would exceed the maximum of <max> speakers per proposal. Currently: <current> speaker(s) and <pending> pending invitation(s)." |
| Còn lại | `None` |

---

<a id="u311"></a>

### U311 `event_uses_feedback`
`agenda/rules.py:87-90` · hàm (predicate quyền) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` hoặc `None` | không được dùng |
| `event` | tham số | `Event`, hoặc đối tượng có thuộc tính `event`, hoặc rỗng | có thuộc tính `event`; không có (dùng chính đối tượng); rỗng |
| cờ `use_feedback` | cấu hình | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Sự kiện xác định được là rỗng | Trả về chính giá trị rỗng đó (falsy) |
| Có sự kiện | Giá trị cờ `use_feedback` (True/False) |

---

<a id="u312"></a>

### U312 `draw_ascii_schedule`
`agenda/views/ascii.py:249-252` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | dữ liệu lịch theo ngày | — |
| `output_format` | tham số | str, mặc định `"table"` | `"list"`; giá trị khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `output_format == "list"` | Lịch dạng danh sách (`draw_schedule_list(data)`) |
| Giá trị khác (kể cả `"table"`) | Lịch dạng lưới, độ rộng cột 20 (`draw_schedule_grid(data, col_width=20)`) |

---

<a id="u313"></a>

### U313 `SignupMixin.dispatch`
`agenda/views/talk.py:319-326` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user.is_authenticated` | request | bool | True; False |
| `self.submission` | self | `Submission` | bài đang xem |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Chưa đăng nhập | Chuyển hướng tới trang đăng nhập; sau đăng nhập quay về trang công khai của bài, mốc `#signup` |
| Đã đăng nhập | Xử lý tiếp như view thông thường (`dispatch` của lớp cha) |

---

<a id="u314"></a>

### U314 `FeedbackWriteSerializer.__init__`
`api/serializers/feedback.py:26-30` · phương thức (khởi tạo) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self (từ context) | `Event` hoặc `None` | có; không |

**Output** (thay đổi trạng thái serializer)

| Điều kiện | Kết quả |
|---|---|
| Có sự kiện | Trường `submission` chỉ nhận bài đã lên lịch của sự kiện; trường `speaker` chỉ nhận diễn giả của sự kiện |
| Không có sự kiện | Giữ nguyên tập lựa chọn mặc định của trường |

---

<a id="u315"></a>

### U315 `MailTemplateSerializer.validate_subject`
`api/serializers/mail.py:22-25` · phương thức (validator) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str | không có placeholder; placeholder hợp lệ với mẫu; placeholder không hợp lệ |
| `self.instance` | self | `MailTemplate` hoặc `None` | đang sửa mẫu có sẵn; tạo mẫu mới (dùng mẫu tạm gắn `self.event`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi placeholder trong `value` hợp lệ với mẫu | Trả về `value` nguyên vẹn |
| Có placeholder không hợp lệ | `ValidationError` |

---

<a id="u316"></a>

### U316 `AnswerOptionViewSet.get_queryset`
`api/views/question.py:184-194` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu hỏi người dùng được xem | DB | tập `Question` | — |
| kiểu câu hỏi | DB | enum | chọn một; chọn nhiều; kiểu khác |
| tham số `expand` | request | — | có / không có `question.tracks`, `question.submission_types` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Queryset các lựa chọn thuộc câu hỏi người dùng được xem, và chỉ của câu hỏi kiểu chọn một hoặc chọn nhiều |
| Có mở rộng | Nạp kèm track / loại bài của câu hỏi; tập bản ghi không đổi |

---

<a id="u317"></a>

### U317 `AnswerOptionViewSet.get_unversioned_serializer_class`
`api/views/question.py:196-199` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.action` | self | str | `"create"`; hành động khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `action == "create"` | `AnswerOptionCreateSerializer` |
| Còn lại | Serializer mặc định của view |

---

<a id="u318"></a>

### U318 `ScheduleViewSet.release`
`api/views/schedule.py:158-198` · phương thức (action) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.data` | request | dict `{version, comment}` | hợp lệ; không hợp lệ (ví dụ thiếu tên phiên bản) |
| lịch đang soạn | DB | `Schedule` | — |
| tên phiên bản | tham số | str | chưa từng phát hành; đã phát hành |
| `request.user` | request | `User` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Dữ liệu không hợp lệ | HTTP 400 với lỗi theo trường |
| Phiên bản đã được phát hành | HTTP 400, lỗi `version`: "This schedule version was already released." |
| Còn lại | HTTP 201, dữ liệu của lịch vừa phát hành. Lịch đang soạn được đóng băng thành phiên bản mới, tạo lịch đang soạn mới; không gửi thư cho diễn giả |

---

<a id="u319"></a>

### U319 `SpeakerViewSet.can_change_submissions`
`api/views/speaker.py:94-98` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không |
| quyền `submission.orga_update_submission` | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | Giá trị rỗng (`None`) |
| Có sự kiện | `True` nếu người dùng có quyền sửa bài của sự kiện, ngược lại `False` |

---

<a id="u320"></a>

### U320 `SpeakerViewSet.get_serializer_context`
`api/views/speaker.py:117-130` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không |
| quyền `submission.orga_list_submission` | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | Context mặc định, không thêm khóa |
| Có sự kiện | Thêm `questions` (câu hỏi người dùng được xem), `submissions` (bài người dùng được xem) |
| Có sự kiện, người dùng có quyền liệt kê bài | `public_tags` = `public_resources` = False |
| Có sự kiện, không có quyền | `public_tags` = `public_resources` = True |

---

<a id="u321"></a>

### U321 `TeamViewSet.invite`
`api/views/team.py:100-121` · phương thức (action) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| nhóm theo URL | DB | `Team` | — |
| `request.data["email"]` | request | str | email hợp lệ; không hợp lệ hoặc thiếu; email đã có lời mời hoặc đã là thành viên |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Email không hợp lệ hoặc thiếu | HTTP 400 với lỗi theo trường |
| Không tạo được lời mời (ví dụ đã được mời) | HTTP 400 với thông báo lỗi đầu tiên |
| Còn lại | HTTP 201 với dữ liệu lời mời; lời mời được lưu và thư mời được gửi |

---

<a id="u322"></a>

### U322 `EventStartpage.access_code`
`cfp/views/event.py:49-56` · thuộc tính (cached, đưa vào context) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `?access_code=` | request (GET) | str | không có / rỗng; khớp một mã của sự kiện (không phân biệt hoa thường); không khớp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có tham số | `None` |
| Có mã của sự kiện khớp | Mã truy cập đó (mã đầu tiên nếu có nhiều mã khớp) |
| Không có mã nào khớp | `None` |

**Tùy chọn**
- Ghi chú: thuộc tính không kiểm tra mã còn hiệu lực hay không.

---

<a id="u323"></a>

### U323 `DeleteAccountView.post`
`cfp/views/user.py:634-642` · phương thức tĩnh (view) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `POST["really"]` | request | str | có giá trị (đã tick xác nhận); không có / rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có xác nhận | Tài khoản bị vô hiệu hóa, người dùng bị đăng xuất, thông báo "Your account has now been deleted.", chuyển về trang chủ sự kiện |
| Không có xác nhận | Thông báo lỗi "Are you really sure? Please tick the box", chuyển về trang tài khoản kèm `?really` |

---

<a id="u324"></a>

### U324 `ImageField.validate`
`common/forms/fields.py:181-185` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | file mới tải lên; file đã lưu; rỗng | — |
| nội dung ảnh | tham số | — | ảnh hợp lệ; không phải ảnh hoặc hỏng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trường bắt buộc mà `value` rỗng | `ValidationError` (kiểm tra mặc định của trường) |
| `value` là file mới tải lên, nội dung không phải ảnh hợp lệ | `ValidationError` |
| `value` là file mới tải lên hợp lệ | Không lỗi |
| `value` là file đã lưu | Không kiểm tra lại nội dung, không lỗi |

---

<a id="u325"></a>

### U325 `CssField.clean`
`common/forms/fields.py:214-220` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | cặp (file tải lên, văn bản CSS) | — |
| cần kiểm tra bổ sung | self (đặt trong lúc làm sạch) | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Quá trình làm sạch đánh dấu cần kiểm tra bổ sung | Chạy `validate` và các validator của trường trên giá trị đã làm sạch; lỗi thì ném `ValidationError` |
| Không cần kiểm tra bổ sung | Bỏ qua bước đó |
| Không có lỗi | Trả về giá trị đã làm sạch |

---

<a id="u326"></a>

### U326 `_save_image_as_webp`
`common/image.py:76-103` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `img` | tham số | ảnh PIL | — |
| `field` | tham số | trường file của model | — |
| `filename` | tham số | str | tên file đích |
| `source` | tham số | file nguồn đang xử lý | — |
| tên file đang lưu trong DB | DB | str | trùng tên file nguồn; khác (người dùng đã tải ảnh mới trong lúc xử lý) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Ảnh được ghi thành file WebP (chất lượng 95) |
| Tên file trong DB vẫn là file nguồn | Bản ghi được cập nhật trỏ tới file WebP; trả `True` |
| Tên file trong DB đã đổi | File WebP vừa ghi bị xóa, bản ghi giữ nguyên; trả `False` |

---

<a id="u327"></a>

### U327 `get_thumbnail_field_name`
`common/image.py:187-191` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `image.field.name` | tham số | str | tên trường ảnh, ví dụ `avatar` |
| `size` | tham số | str | `"default"`; giá trị khác (ví dụ `"tiny"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `size` = `"default"` | `"<tên>_thumbnail"` |
| Còn lại | `"<tên>_thumbnail_<size>"` |

---

<a id="u328"></a>

### U328 `SessionValidityMiddleware.__call__`
`common/middleware/security.py:64-65` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | `HttpRequest` | — |
| kết quả `_gate(request)` | self | phản hồi hoặc rỗng | có phản hồi chặn; rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `_gate` trả phản hồi | Trả phản hồi đó, không gọi tầng sau |
| Còn lại | Phản hồi của tầng xử lý kế tiếp |

---

<a id="u329"></a>

### U329 `SessionValidityMiddleware.login_url`
`common/middleware/security.py:94-97` · phương thức tĩnh · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.event` | request | `Event`, rỗng, hoặc không có thuộc tính | có; rỗng / không có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có sự kiện | Chuỗi URL đăng nhập ban tổ chức của sự kiện |
| Không có | URL của `orga:login` |

---

<a id="u330"></a>

### U330 `CachedFile.session_key_for_request`
`common/models/file.py:43-46` · phương thức tĩnh · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| khóa phiên | request | str hoặc rỗng | có; rỗng / `None` |
| `salt` | tham số | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có khóa phiên | `"<khóa>!<salt>"` |
| Không có | `None` |

---

<a id="u331"></a>

### U331 `ActivityLog.json_data`
`common/models/log.py:61-64` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.data` | DB | dict hoặc `None` | `None`; `{}`; dict khác rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `data` khác rỗng | `data` |
| Còn lại | `{}` |

---

<a id="u332"></a>

### U332 `ColourColumn.value`
`common/tables/columns.py:145-148` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | có thuộc tính `color`; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có thuộc tính `color` | `str(value)` |
| Còn lại | `value` giữ nguyên |

---

<a id="u333"></a>

### U333 `QuestionColumn.apply_custom_ordering`
`common/tables/columns.py:497-507` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `queryset` | tham số | QuerySet | — |
| `is_descending` | tham số | bool | True; False |
| `self.question` | self | `Question` | đối tượng câu hỏi (bài nộp / diễn giả / người review) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Cặp `(queryset, [khóa])`; queryset được thêm annotation `_question_<id>_answer` = câu trả lời của dòng cho câu hỏi này |
| `is_descending` = True | Khóa = `"-_question_<id>_answer"` |
| False | Khóa = `"_question_<id>_answer"` |

---

<a id="u334"></a>

### U334 `TableSerializer.__init__`
`common/tables/export.py:47-49` · phương thức (khởi tạo) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `options` | tham số | dict hoặc `None` | `None`; dict có khóa trùng / không trùng mặc định |

**Output** (trạng thái)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `self.event` = `event` |
| `options` = `None` | `self.options` = tùy chọn mặc định của sự kiện |
| Có `options` | `self.options` = mặc định, ghi đè bằng `options` ở khóa trùng |

---

<a id="u335"></a>

### U335 `render_export`
`common/tables/export.py:414-421` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event`, `user` | tham số | `Event`, `User` | — |
| `config["serializer"]` | tham số | str | định dạng có đăng ký; không có |
| `config["serializer_options"]` | tham số | dict hoặc rỗng | — |
| `file` | tham số | đối tượng ghi được | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Định dạng không có | `ExportError("unknown format")` |
| Còn lại | Bảng xuất được dựng theo `config` và quyền của `user`, ghi vào `file` theo múi giờ sự kiện |

---

<a id="u336"></a>

### U336 `TableFilter.field`
`common/tables/filters.py:124-126` · thuộc tính · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._field` | self | str hoặc rỗng | rỗng; có |
| `self.name` | self | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `_field` khác rỗng | `_field` |
| Còn lại | `name` |

---

<a id="u337"></a>

### U337 `TableFilter.template_name`
`common/tables/filters.py:132-135` · thuộc tính · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.control` | self | hằng điều khiển | `RANGE`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `RANGE` | `"common/tables/controls/range.html"` |
| Còn lại | `"common/tables/controls/widget.html"` |

---

<a id="u338"></a>

### U338 `BooleanFilter.get_pills`
`common/tables/filters.py:403-404` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | truthy; falsy |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Truthy | Nhãn bộ lọc của giá trị `"true"` |
| Falsy | Nhãn bộ lọc của giá trị `"false"` |

---

<a id="u339"></a>

### U339 `TableFilterSet.filtered_count`
`common/tables/filters.py:601-605` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._filtered_qs` | self | QuerySet hoặc `None` | `None`; có (0 hoặc nhiều dòng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `None` | `0` |
| Còn lại | Số dòng của queryset đã lọc |

---

<a id="u340"></a>

### U340 `title_segment`
`common/templatetags/page_title.py:9-13` · hàm (filter template) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str | rỗng / chỉ khoảng trắng; chỉ `::`; có nội dung (có / không có `::` cuối) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Sau khi bỏ khoảng trắng và `::` cuối còn nội dung | `"<nội dung> :: "` |
| Còn lại | `""` |

---

<a id="u341"></a>

### U341 `render_markdown_plaintext`
`common/templatetags/rich_text.py:377-382` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | str hoặc rỗng | rỗng / `None`; Markdown có định dạng; chuỗi thường |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `""` |
| Còn lại | Văn bản thuần sau khi render Markdown và bỏ mọi thẻ HTML, không có khoảng trắng đầu cuối |

---

<a id="u342"></a>

### U342 `_channel_luminance`
`common/ui.py:112-113` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `c` | tham số | float | [0, 1]; biên 0.03928 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `c` ≤ 0.03928 | `c / 12.92` |
| `c` > 0.03928 | `((c + 0.055) / 1.055) ** 2.4` |

---

<a id="u343"></a>

### U343 `CreateOrUpdateView.get_log_action`
`common/views/generic.py:190-191` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.permission_action` | self | str | `"create"`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `"create"` | `".create"` |
| Còn lại | `".update"` |

---

<a id="u344"></a>

### U344 `CRUDView.permission_object`
`common/views/generic.py:519-523` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.is_generic` | self | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| True | Đối tượng quyền chung (`get_generic_permission_object`) |
| False | Đối tượng quyền riêng (`get_permission_object`) |

---

<a id="u345"></a>

### U345 `CRUDView.get_back_button`
`common/views/generic.py:540-541` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.next_url` | self | str hoặc rỗng | có; rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `next_url` | Nút quay lại trỏ tới `next_url` |
| Rỗng | Nút quay lại trỏ tới trang danh sách |

---

<a id="u346"></a>

### U346 `OrgaTableMixin._clamp_page_size`
`common/views/generic.py:688-693` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `size` | tham số | int | nhỏ hơn / bằng / lớn hơn giới hạn |
| giới hạn tối đa | self (`max_page_size`) hoặc cấu hình (`MAX_PAGINATION_LIMIT`) | int hoặc rỗng | rỗng / 0; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có giới hạn | `min(giới hạn, size)` |
| Không có giới hạn | `size` |

---

<a id="u347"></a>

### U347 `OrgaTableMixin.get_table_kwargs`
`common/views/generic.py:704-710` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.event`, `request.user` | request | — | có; không có thuộc tính |
| `self.filterset` | self | `TableFilterSet` hoặc rỗng | có; rỗng / không có |

**Output**: dict tham số khởi tạo bảng

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tham số của lớp cha + `event`, `user` (thiếu thì `None`) |
| Có `filterset` | Thêm `filterset` |

---

<a id="u348"></a>

### U348 `Filterable.filterset`
`common/views/mixins.py:82-94` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bộ lọc của view | self | list | rỗng; có |
| tham số GET | request | `QueryDict` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bộ lọc | `None` |
| Có | `TableFilterSet` với dữ liệu GET, ngữ cảnh lọc, `form_id` = `"filter-form-<tên bảng lọc>"` |

---

<a id="u349"></a>

### U349 `EventForm._init_attendee_signup_fields`
`event/interfaces/forms/event.py:250-268` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| loại bài của sự kiện | DB | QuerySet | có / không yêu cầu đăng ký khán giả |
| cờ `use_tracks` | DB | bool | True; False |
| track của sự kiện | DB | QuerySet | có / không yêu cầu đăng ký khán giả |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Trường loại bài: lựa chọn = loại bài của sự kiện; giá trị đầu = loại yêu cầu đăng ký |
| `use_tracks` = False | Bỏ trường track |
| True | Trường track: lựa chọn = track của sự kiện; giá trị đầu = track yêu cầu đăng ký |

---

<a id="u350"></a>

### U350 `BaseEventExtraLinkFormSet.save_new`
`event/interfaces/forms/event.py:429-434` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form liên kết | — |
| `commit` | tham số | bool | True; False |
| `self.role` | self | str | vai trò của formset |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Trả đối tượng liên kết mới có `role` = vai trò của formset |
| `commit` = True | Đối tượng được lưu |
| False | Chưa lưu |

---

<a id="u351"></a>

### U351 `TrustedPlainMailTextPlaceholder.render`
`mail/domain/placeholders.py:165-166` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `context` | tham số | dict | có đủ các khóa đối số; thiếu khóa |
| `self._func`, `self._args` | self | hàm, list tên | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đủ khóa | Kết quả của hàm gọi với các đối số lấy từ `context` |
| Thiếu khóa | `KeyError` |

---

<a id="u352"></a>

### U352 `BaseRichMailTextPlaceholder.explanation`
`mail/domain/placeholders.py:195-197` · thuộc tính · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._explanation` | self | str hoặc rỗng | rỗng / `None`; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có | `_explanation` |
| Rỗng | `""` |

---

<a id="u353"></a>

### U353 `render_template_to_mail`
`mail/domain/render.py:119-148` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template` | tham số | `MailTemplate` | chưa lưu; đã lưu |
| `locale`, `safe_extra_context`, `context_kwargs` | tham số | — | như U284 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mẫu chưa lưu | `ValueError` "render_template_to_mail requires a saved MailTemplate; …" |
| Còn lại | Thư từ U284 với tiêu đề, nội dung, sự kiện của mẫu; gắn `template`, `reply_to`, `bcc` của mẫu |

---

<a id="u354"></a>

### U354 `deliver_payload`
`mail/domain/smtp.py:202-238` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `to` | tham số | str hoặc list | sau lọc (U121) rỗng; còn địa chỉ |
| `event`, `subject`, `body`, `html`, `reply_to`, `cc`, `bcc`, `attachments` | tham số | — | — |
| backend SMTP | môi trường | — | gửi được; lỗi |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không còn người nhận | Không gửi, không lỗi |
| Còn lại | Dựng thư với người gửi, reply-to, backend theo U078 và gửi đồng bộ |
| Backend lỗi | Ném lại lỗi của backend |

---

<a id="u355"></a>

### U355 `expire_stale_mails_periodic`
`mail/receivers.py:13-20` · hàm (receiver định kỳ) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| số thư hết hạn | DB | int | 0; > 0 |
| lần chạy thành công trước | môi trường | — | trong vòng 15 phút; quá 15 phút |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Chạy thành công cách đây < 15 phút | Không chạy |
| Còn lại | Đánh dấu hết hạn các thư xếp hàng quá cũ |
| Có thư bị hết hạn | Ghi log cảnh báo "Expired <n> stale queued mails" |

---

<a id="u356"></a>

### U356 `task_send_outbox_mails`
`mail/tasks.py:180-199` · hàm (tác vụ nền) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event_id` | tham số | int | sự kiện có thật |
| `mail_pks` | tham số | list int | — |
| `requestor_id` | tham số | int hoặc `None` | `None`; id có / không tồn tại |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Kết quả gửi các thư trong hộp thư đi của sự kiện, có cập nhật tiến độ |
| Có `requestor_id` tồn tại | Người thực hiện = người dùng đó |
| Còn lại | Người thực hiện = `None` |

---

<a id="u357"></a>

### U357 `ReviewAssignImportForm.clean_import_file`
`orga/forms/review.py:243-249` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| file tải lên | form | file | JSON hợp lệ; không phải JSON; không phải UTF-8 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| JSON hợp lệ | Dữ liệu đã đọc |
| Còn lại | `ValidationError` với thông điệp lỗi JSON của form |

---

<a id="u358"></a>

### U358 `RemoveSpeakerForm.__init__`
`orga/forms/submission.py:45-48` · phương thức (khởi tạo) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `can_delete_profile` | tham số | bool | True; False (mặc định) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| False | Form không có trường `delete_profile` |
| True | Form giữ trường `delete_profile` |

---

<a id="u359"></a>

### U359 `AddSpeakerForm._render_invite`
`orga/forms/submission.py:135-154` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `locale` | tham số | str | — |
| `self.submission` | self | `Submission` hoặc `None` | có; không |
| mẫu thư mời | self | `MailTemplate` | placeholder có / không có dữ liệu |

**Output**: dict `{subject, text}`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tiêu đề và nội dung mẫu đã điền placeholder theo ngôn ngữ `locale`; placeholder thiếu dữ liệu được giữ nguyên, không lỗi |
| Có bài | Ngữ cảnh gồm sự kiện và bài |
| Không có | Ngữ cảnh chỉ gồm sự kiện |

---

<a id="u360"></a>

### U360 `add_html_below_session_pages`
`orga/receivers.py:36-45` · hàm (receiver) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| văn bản `texts.agenda_session_below` | DB (cài đặt hiển thị của sự kiện) | str hoặc không có | không có / rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có văn bản | HTML đã render Markdown của văn bản |
| Còn lại | `""` |

---

<a id="u361"></a>

### U361 `SubmitterAccessCodeTable.render_maximum_uses`
`orga/tables/cfp.py:77-78` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.maximum_uses` | DB | int hoặc `None` | `None`; 0; ≥ 1 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| ≥ 1 | Số đó |
| `None` hoặc 0 | `"∞"` |

---

<a id="u362"></a>

### U362 `SubmitterAccessCodeTable.value_submission_types`
`orga/tables/cfp.py:83-86` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| loại bài của mã truy cập | DB | QuerySet | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | List tên các loại bài (rỗng nếu không có) |

---

<a id="u363"></a>

### U363 `TrackTable.__init__`
`orga/tables/cfp.py:181-185` · phương thức (khởi tạo) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| cờ `attendee_signup` của sự kiện | DB | bool | bật; tắt |

**Output** (`self.exclude`)

| Điều kiện | Kết quả |
|---|---|
| Tắt | Thêm cột `attendee_signup_required` vào danh sách ẩn |
| Bật | Giữ nguyên |

---

<a id="u364"></a>

### U364 `SpeakerInformationTable.__init__`
`orga/tables/speaker.py:63-67` · phương thức (khởi tạo) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| sự kiện có track đang dùng | DB | bool | True; False |

**Output** (`self.exclude`)

| Điều kiện | Kết quả |
|---|---|
| False | Thêm cột `limit_tracks` vào danh sách ẩn |
| True | Giữ nguyên |

---

<a id="u365"></a>

### U365 `SpeakerTable.value_has_arrived`
`orga/tables/speaker.py:285-288` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.accepted_submission_count` | DB | int | 0 / `None`; ≥ 1 |
| `record.has_arrived` | DB | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bài được chấp nhận | `None` |
| Còn lại | `has_arrived` |

---

<a id="u366"></a>

### U366 `SpeakerTable.render_speaker_type`
`orga/tables/speaker.py:318-321` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.is_managed` | DB | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| True | "Managed" |
| False | "Self-managed" |

---

<a id="u367"></a>

### U367 `ReviewTable._raw_score`
`orga/tables/submission.py:506-507` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | số hoặc `None` | `None`; 0; số thực (ví dụ 2.25, 2.35) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `None` | `None` |
| Còn lại | `Decimal` làm tròn 1 chữ số thập phân (0 → `Decimal("0.0")`) |

---

<a id="u368"></a>

### U368 `RecoverView.dispatch`
`orga/views/auth.py:126-131` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| token khôi phục | request (URL) | str | khớp người dùng; không khớp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không khớp | Trang báo token không hợp lệ |
| Khớp | Xử lý request bình thường, `self.user` = người dùng tìm được |

---

<a id="u369"></a>

### U369 `CfPTextDetail.form_valid`
`orga/views/cfp.py:157-179` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form văn bản CfP | hợp lệ |
| `self.sform` | self | form cài đặt sự kiện | hợp lệ; không hợp lệ (không đạt được qua POST) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Form phụ không hợp lệ | Thông báo lỗi lưu; hiển thị lại form |
| Còn lại | Lưu CfP và cài đặt sự kiện trong một transaction; ghi nhật ký `pretalx.cfp.update` và `pretalx.event.update` cho các thay đổi; thông báo đã lưu; chuyển hướng như lớp cha |

---

<a id="u370"></a>

### U370 `QuestionView.target_tables`
`orga/views/cfp.py:249-251` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.list_target_slugs` | self | list str | rỗng; một hay nhiều đối tượng câu hỏi |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Dict slug → bảng câu hỏi của đối tượng đó (rỗng nếu danh sách rỗng) |

---

<a id="u371"></a>

### U371 `AccessCodeView.get_context_data`
`orga/views/cfp.py:766-774` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.action` | self | str | `detail`; `update`; khác |
| bài dùng mã | DB | QuerySet | có bài nháp / không nháp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `detail` / `update` | Ngữ cảnh có `submissions` = bài dùng mã, trừ bài nháp, kèm diễn giả đã sắp |
| Khác | Ngữ cảnh lớp cha |

---

<a id="u372"></a>

### U372 `EventReviewSettings.scores_formset`
`orga/views/event.py:421-439` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| phương thức request | request | str | `POST`; khác |
| hạng mục điểm của sự kiện | DB | QuerySet | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Formset hạng mục điểm của sự kiện (cho xóa, không có dòng trống thêm, tiền tố `scores`) |
| POST | Gắn dữ liệu POST |
| Khác | Không gắn dữ liệu |

---

<a id="u373"></a>

### U373 `TableExportView.get_queryset`
`orga/views/exports.py:58-64` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bảng người dùng được xuất | quyền | list lớp bảng | — |
| cấu hình xuất đã lưu | DB | QuerySet | thuộc bảng được phép / không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Cấu hình xuất đã lưu của sự kiện mà bảng nằm trong danh sách được phép |

---

<a id="u374"></a>

### U374 `TableExportView.table_picker_form`
`orga/views/exports.py:89-94` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.export_table_class` | self | lớp bảng hoặc rỗng | đã chọn; chưa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đã chọn bảng | `None` |
| Chưa | Form chọn bảng với các lựa chọn được phép |

---

<a id="u375"></a>

### U375 `ExportDownloadMixin.get_async_download_filename`
`orga/views/exports.py:205-210` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tên bản xuất | self | str | slug hóa ra rỗng; có |
| slug, múi giờ sự kiện | DB | — | — |
| đuôi file của bộ chuyển đổi | self | str | ví dụ `csv`, `xlsx` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `"<slug sự kiện>_<tên>_<YYYY-MM-DD_HH-MM>.<đuôi>"`; tên = slug của tên bản xuất, rỗng thì `"export"`; thời gian theo múi giờ sự kiện |

---

<a id="u376"></a>

### U376 `ReviewDashboard.can_accept_submissions`
`orga/views/review.py:100-107` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài ở trạng thái `SUBMITTED` | DB | — | có; không |
| quyền chấp nhận / từ chối bài | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có bài `SUBMITTED` và có quyền | `True` |
| Còn lại | `False` |

---

<a id="u377"></a>

### U377 `BulkReview._build_row`
`orga/views/review.py:300-308` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission`, `form` | tham số | — | — |
| `state` | tham số | str | `"initial"` (mặc định); `"saved"`; `"error"` |
| `self.categories` | self | list hạng mục điểm | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `{submission, form, score_fields: [trường điểm theo từng hạng mục], state}` |

---

<a id="u378"></a>

### U378 `SpeakerDetail.mails`
`orga/views/speaker.py:160-170` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.can_view_history` | self | bool | True; False |
| thư của sự kiện | DB | QuerySet | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không xem lịch sử | QuerySet rỗng |
| Còn lại | Thư đã gửi tới diễn giả này, không trùng, mới gửi trước |

---

<a id="u379"></a>

### U379 `SpeakerInvite.get_object`
`orga/views/speaker.py:276-280` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| hồ sơ diễn giả | DB | `SpeakerProfile` | có tài khoản; chưa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có tài khoản | `Http404` |
| Chưa | Hồ sơ đó |

---

<a id="u380"></a>

### U380 `SubmissionDelete.action_object_name`
`orga/views/submission.py:330-334` · thuộc tính · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.use_confirm_dialog` | self | bool | True; False |
| tiêu đề bài | DB | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| True | Tiêu đề bài |
| False | `""` |

---

<a id="u381"></a>

### U381 `UserForm.__init__`
`person/interfaces/forms/auth.py:281-303` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request`, `hide_login`, `hide_register`, `no_buttons`, `password_reset_link`, `success_url` | tham số | — | — |
| `orga` | tham số | bool | True; False (mặc định) |
| `event` | kwargs | — | có (bị bỏ); không |

**Output**: form đăng nhập / đăng ký

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lưu các tùy chọn hiển thị; `is_registration = False` |
| `orga` = False | Không có trường `keep_logged_in` |
| `orga` = True | Có trường `keep_logged_in` |

---

<a id="u382"></a>

### U382 `SpeakerProfileForm.clean_locale`
`person/interfaces/forms/profile.py:155-156` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `locale` | form | str | rỗng / thiếu; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có giá trị | Giá trị đó |
| Rỗng | `None` |

---

<a id="u383"></a>

### U383 `ProfilePictureMixin.avatar_url`
`person/models/picture.py:41-50` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ảnh đại diện | DB | `ProfilePicture` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có ảnh | URL avatar tương đối của ảnh |
| Không | `None` |

---

<a id="u384"></a>

### U384 `validate_username`
`person/models/user.py:63-69` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str | văn bản thường (kể cả `<`, `>` đơn lẻ); có Markdown / HTML |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Render Markdown (bỏ `<p>`, giải mã thực thể) khác giá trị gốc | `ValidationError` "Your username must not contain HTML or other markup." |
| Còn lại | `None` |

---

<a id="u385"></a>

### U385 `User.get_initials`
`person/models/user.py:204-205` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tên hiển thị | self | str | rỗng; 1 từ; 2 từ; ≥ 3 từ |

**Output**: str in hoa

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `""` |
| Còn lại | Ký tự đầu của tối đa 2 từ đầu, in hoa |

---

<a id="u386"></a>

### U386 `active_schedule_pks`
`schedule/domain/room.py:35-39` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| lịch hiện tại của `event` | DB | `Schedule` hoặc `None` | không có; có |

**Output**: list pk

| Điều kiện | Kết quả |
|---|---|
| Có lịch hiện tại | `[pk lịch nháp, pk lịch hiện tại]` |
| Không | `[pk lịch nháp]` |

---

<a id="u387"></a>

### U387 `Schedule.previous_schedule`
`schedule/models/schedule.py:113-118` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.published` | self | datetime hoặc `None` | `None` (lịch nháp); có |
| các lịch khác của sự kiện | DB | list | rỗng; có (phát hành trước / sau) |

**Output**: `Schedule` hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| Lịch đã phát hành | Lịch khác phát hành trước nó, mới nhất |
| Lịch nháp | Lịch khác phát hành mới nhất |
| Không có lịch phù hợp | `None` |

---

<a id="u388"></a>

### U388 `TalkSlot.event`
`schedule/models/slot.py:156-158` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài của slot | DB | `Submission` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có bài | Sự kiện của bài |
| Không | Sự kiện của lịch |

---

<a id="u389"></a>

### U389 `TalkSlot.frab_slug`
`schedule/models/slot.py:232-241` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tiêu đề bài | DB | str | có ký tự Latin / có dấu; chỉ ký tự không ASCII hoặc ký tự đặc biệt |
| slug sự kiện, pk bài, hậu tố slot | DB | — | — |

**Output**: str

| Điều kiện | Kết quả |
|---|---|
| Tiêu đề sau khi làm sạch (khoảng trắng → `-`, chữ thường, bỏ dấu / ký tự không hợp lệ, bỏ `-` hai đầu) khác rỗng | `<slug>-<pk><hậu tố>-<tiêu đề>` |
| Rỗng | `<slug>-<pk><hậu tố>` |

---

<a id="u390"></a>

### U390 `talks_for_event`
`submission/domain/queries/submission.py:178-185` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| lịch hiện tại của `event` | DB | `Schedule` hoặc `None` | có; không |

**Output**: QuerySet bài

| Điều kiện | Kết quả |
|---|---|
| Có lịch hiện tại | Bài có slot trong lịch đó (kèm diễn giả đã sắp) |
| Không | Rỗng |

---

<a id="u391"></a>

### U391 `recalculate_event_scores`
`submission/domain/review.py:47-51` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| review của `event` | DB | list | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có review | Không làm gì |
| Có | Điểm của mỗi review được tính lại |

---

<a id="u392"></a>

### U392 `propagate_default_duration`
`submission/domain/submission_type.py:9-13` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài của `submission_type` | DB | list | không có bài thiếu thời lượng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bài thiếu thời lượng | Không làm gì |
| Có | Cập nhật thời lượng (slot) của từng bài theo loại bài |

---

<a id="u393"></a>

### U393 `question_scope_filters`
`submission/interfaces/filters.py:261-287` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `context` | tham số | — | — |
| sự kiện có track hoạt động | DB (khi bộ lọc được gắn) | bool | True; False |

**Output**: list 3 bộ lọc

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `role` (lựa chọn "Accepted or confirmed speakers", "Confirmed speakers"); `track`; `submission_type` (loại bài của sự kiện, không hiển thị màu) |
| — Sự kiện có track hoạt động | Lựa chọn của `track` là track của sự kiện |
| — Không | `track` không có lựa chọn |

---

<a id="u394"></a>

### U394 `ResourcesFilter.filter`
`submission/interfaces/filters.py:392-396` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bool | True; False |

**Output**: QuerySet

| Điều kiện | Kết quả |
|---|---|
| True | Bài có tài nguyên đang hoạt động |
| False | Bài không có tài nguyên đang hoạt động |

---

<a id="u395"></a>

### U395 `_locale_choices`
`submission/interfaces/filters.py:406-411` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ngôn ngữ nội dung của sự kiện | DB | list | rỗng; có |
| số bài theo ngôn ngữ trong phạm vi | DB | dict | có / không có bài ở ngôn ngữ đó |

**Output**: list `FilterChoice`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Mỗi ngôn ngữ nội dung một lựa chọn `(mã, tên, số bài)`; không có bài thì 0 |

---

<a id="u396"></a>

### U396 `CfP.tag_limits`
`submission/models/cfp.py:207-210` · thuộc tính · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| cấu hình trường `tags` | DB | dict hoặc thiếu | thiếu / rỗng (dùng mặc định); có `min` / `max` |

**Output**: `(min, max)`, mỗi phần có thể `None`

| Điều kiện | Kết quả |
|---|---|
| Có cấu hình | `min`, `max` của cấu hình |
| Không | `min`, `max` của cấu hình mặc định |

---

<a id="u397"></a>

### U397 `SubmissionType.default_duration_display`
`submission/models/type.py:86-91` · thuộc tính · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `default_duration` | DB | int hoặc `None` | `None` / 0; > 0 |

**Output**: str

| Điều kiện | Kết quả |
|---|---|
| Không có | `""` |
| Có | "<Nhãn trường>: <thời lượng dễ đọc>" |

---

<a id="u398"></a>

### U398 `reviewer_can_create_tags`
`submission/rules.py:13-21` · predicate · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giai đoạn review đang hoạt động | DB | — | không có; `can_tag_submissions` = `create_tags`; khác |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Có giai đoạn với `create_tags` | `True` |
| Còn lại | `False` |

---

<a id="u399"></a>

### U399 `can_be_removed`
`submission/rules.py:84-90` · predicate · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | `Submission` hoặc falsy | falsy; trạng thái `DRAFT`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `obj` falsy | Chính `obj` |
| Không phải `DRAFT` | `True` |
| `DRAFT` | `False` |

---

<a id="u400"></a>

### U400 `can_view_reviewer_names`
`submission/rules.py:121-129` · predicate · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giai đoạn review đang hoạt động | DB | — | không có; cho xem tên reviewer; không cho |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Có giai đoạn cho xem tên | `True` |
| Còn lại | `False` |
