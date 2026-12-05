# Chạy lại các test case hộp trắng của U243 (mail_backend_for_event) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U243.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_domain_smtp_units.py::test_mail_backend_for_event_returns_custom_backend[False-True-10]' `
    'Unit/whitebox/test_mail_domain_smtp_units.py::test_mail_backend_for_event_returns_default_mailer'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U243 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
