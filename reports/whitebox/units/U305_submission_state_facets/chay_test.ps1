# Chạy lại các test case hộp trắng của U305 (submission_state_facets) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U305.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_domain_queries_submission_units.py::test_submission_state_facets_with_and_without_usable_states'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U305 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
