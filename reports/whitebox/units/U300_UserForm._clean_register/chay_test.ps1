# Chạy lại các test case hộp trắng của U300 (UserForm._clean_register) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U300.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U300_UserForm__clean_register.py::test_user_form_clean_register_mismatched_passwords_and_duplicate_email' `
    'Unit/bo_test_c2/test_U300_UserForm__clean_register.py::test_user_form_clean_register_valid_passwords_and_unique_email'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U300 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
