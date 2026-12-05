# Chạy lại các test case hộp trắng của U273 (_score_prefix) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U273.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_receivers_units.py::test_score_prefix_matches_known_prefixes[independent_score_7-independent_score_]' `
    'Unit/whitebox/test_common_receivers_units.py::test_score_prefix_matches_known_prefixes[other-None]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U273 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
