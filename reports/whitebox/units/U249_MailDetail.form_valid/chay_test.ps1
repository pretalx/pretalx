# Chạy lại các test case hộp trắng của U249 (MailDetail.form_valid) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U249.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U249_MailDetail_form_valid.py::test_mail_detail_form_valid_send_action_with_errors' `
    'Unit/bo_test_c2/test_U249_MailDetail_form_valid.py::test_mail_detail_form_valid_save_action' `
    'Unit/bo_test_c2/test_U249_MailDetail_form_valid.py::test_mail_detail_form_valid_send_action_success'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U249 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
