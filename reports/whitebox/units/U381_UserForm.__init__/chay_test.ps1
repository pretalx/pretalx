# Chạy lại các test case hộp trắng của U381 (UserForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U381.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_person_forms_auth_units.py::test_user_form_init_handles_keep_logged_in_and_event_kwarg[False]' `
    'Unit/whitebox/test_person_forms_auth_units.py::test_user_form_init_handles_keep_logged_in_and_event_kwarg[True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U381 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
