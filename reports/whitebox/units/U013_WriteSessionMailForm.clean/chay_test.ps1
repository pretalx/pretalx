# Chạy lại các test case hộp trắng của U013 (WriteSessionMailForm.clean) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U013.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_forms_compose_units.py::test_write_session_mail_form_clean_filters_schedule_slots_and_managed_exclude' `
    'Unit/whitebox/test_mail_forms_compose_units.py::test_write_session_mail_form_clean_with_added_speakers_only_and_no_narrowing' `
    'Unit/whitebox/test_mail_forms_compose_units.py::test_write_session_mail_form_clean_without_filters_or_schedule_and_managed_only' `
    'Unit/whitebox/test_mail_forms_compose_units.py::test_write_session_mail_form_clean_requires_filter_or_explicit_recipients'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U013 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
