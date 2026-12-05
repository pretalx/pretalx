# Chạy lại các test case hộp trắng của U018 (get_mail_context) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U018.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_domain_context_units.py::test_get_mail_context_resolves_placeholders_slot_and_extra_context' `
    'Unit/whitebox/test_mail_domain_context_units.py::test_get_mail_context_preserves_explicit_slot_and_handles_empty_kwargs' `
    'Unit/whitebox/test_mail_domain_context_units.py::test_get_mail_context_skips_incomplete_submission_slot_and_keeps_account_links[None-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U018 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
