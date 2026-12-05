# Chạy lại các test case hộp trắng của U194 (update_review_phase) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U194.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_domain_review_units.py::test_update_review_phase_deactivates_expired_phase_and_activates_next' `
    'Unit/whitebox/test_submission_domain_review_units.py::test_update_review_phase_returns_none_when_no_active_or_matching_phase' `
    'Unit/whitebox/test_submission_domain_review_units.py::test_update_review_phase_keeps_active_phase_when_within_window'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U194 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
