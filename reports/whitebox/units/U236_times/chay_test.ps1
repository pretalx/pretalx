# Chạy lại các test case hộp trắng của U236 (times) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U236.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_tt_times_units.py::test_times[0-0 times]' `
    'Unit/whitebox/test_common_tt_times_units.py::test_times[1-once0]' `
    'Unit/whitebox/test_common_tt_times_units.py::test_times[2-twice0]' `
    'Unit/whitebox/test_common_tt_times_units.py::test_times[None-]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U236 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
