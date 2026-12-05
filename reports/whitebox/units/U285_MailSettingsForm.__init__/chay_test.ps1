# Chạy lại các test case hộp trắng của U285 (MailSettingsForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U285.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U285_MailSettingsForm___init.py::test_mail_settings_form_init_masks_stored_password[--]' `
    'Unit/bo_test_c2/test_U285_MailSettingsForm___init.py::test_mail_settings_form_init_masks_stored_password[secret-secret-************************]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U285 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
