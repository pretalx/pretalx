# Chạy lại các test case hộp trắng của U079 (MailSettingsForm.clean) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U079.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py::test_mail_settings_form_clean_allows_localhost_or_encrypted_remote[localhost-False-False]' `
    'Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py::test_mail_settings_form_clean_reports_missing_host_mail_from_and_both_tls_ssl' `
    'Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py::test_mail_settings_form_clean_restores_empty_password_when_username_present' `
    'Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py::test_mail_settings_form_clean_requires_encryption_for_non_localhost'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U079 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
