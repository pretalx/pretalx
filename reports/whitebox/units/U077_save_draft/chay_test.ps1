# Chạy lại các test case hộp trắng của U077 (save_draft) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U077.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_mail_domain_queue_units.py::test_save_draft_persists_with_to_attachments_speakers_and_submissions' `
    'Unit/whitebox/test_mail_domain_queue_units.py::test_save_draft_persists_with_only_to_and_no_m2m' `
    'Unit/whitebox/test_mail_domain_queue_units.py::test_save_draft_returns_none_when_no_recipients_remain'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U077 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
