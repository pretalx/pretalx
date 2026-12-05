# Chạy lại các test case hộp trắng của U349 (EventForm._init_attendee_signup_fields) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U349.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U106_EventForm___init.py::test_event_form_init_with_fonts_tracks_custom_domain_and_non_admin' `
    'Unit/bo_test_c2/test_U106_EventForm___init.py::test_event_form_init_without_fonts_tracks_featured_and_as_admin'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U349 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
