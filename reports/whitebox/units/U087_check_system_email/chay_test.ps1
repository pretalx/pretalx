# Chạy lại các test case hộp trắng của U087 (check_system_email) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U087.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U087_check_system_email.py::test_check_system_email_missing_fields_and_both_tls_ssl' `
    'Unit/bo_test_c2/test_U087_check_system_email.py::test_check_system_email_missing_options_and_invalid_from' `
    'Unit/bo_test_c2/test_U087_check_system_email.py::test_check_system_email_skips_when_app_configs_given'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U087 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
