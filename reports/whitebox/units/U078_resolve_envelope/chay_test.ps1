# Chạy lại các test case hộp trắng của U078 (resolve_envelope) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U078.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_domain_smtp_units.py::test_resolve_envelope_with_custom_smtp_empty_mail_from_and_event_reply_to' `
    'Unit/whitebox/test_mail_domain_smtp_units.py::test_resolve_envelope_with_event_falls_back_to_event_email_and_formats_str' `
    'Unit/whitebox/test_mail_domain_smtp_units.py::test_resolve_envelope_with_event_custom_smtp_and_reply_to_list' `
    'Unit/whitebox/test_mail_domain_smtp_units.py::test_resolve_envelope_without_event'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U078 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
