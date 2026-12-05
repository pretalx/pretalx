# Chạy lại các test case hộp trắng của U310 (validate_speakers_within_limit) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U310.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U310_validate_speakers_within_limit.py::test_validate_speakers_within_limit_allows_within_bound[3-1-1-1]' `
    'Unit/bo_test_c2/test_U310_validate_speakers_within_limit.py::test_validate_speakers_within_limit_raises_when_exceeded[None-50-0-1]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U310 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
