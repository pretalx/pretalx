# Chạy lại các test case hộp trắng của U008 (SubmissionContent.form_valid) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U008.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_create_with_scheduling_and_speaker_mail_error' `
    'Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_update_with_formset_and_change_logging' `
    'Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_create_without_speaker_data' `
    'Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_invalid_formset_on_update' `
    'Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_invalid_questions_form' `
    'Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_invalid_speaker_form' `
    'Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_update_without_formset_or_changes'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U008 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
