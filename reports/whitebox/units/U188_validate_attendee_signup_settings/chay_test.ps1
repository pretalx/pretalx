# Chạy lại các test case hộp trắng của U188 (validate_attendee_signup_settings) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U188.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U188_validate_attendee_signup_settings.py::test_validate_attendee_signup_settings_accepts_none_and_valid_domains' `
    'Unit/bo_test_c2/test_U188_validate_attendee_signup_settings.py::test_validate_attendee_signup_settings_rejects_invalid_types[invalid-not_dict]' `
    'Unit/bo_test_c2/test_U188_validate_attendee_signup_settings.py::test_validate_attendee_signup_settings_rejects_invalid_types[value1-domains_not_list]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U188 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
