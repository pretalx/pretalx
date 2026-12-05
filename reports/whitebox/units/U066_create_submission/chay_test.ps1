# Chạy lại các test case hộp trắng của U066 (create_submission) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U066.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_domain_submission_units.py::test_create_submission_full_side_effects' `
    'Unit/whitebox/test_submission_domain_submission_units.py::test_create_submission_draft_minimal_path' `
    'Unit/whitebox/test_submission_domain_submission_units.py::test_create_submission_raises_on_before_signal_veto'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U066 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
