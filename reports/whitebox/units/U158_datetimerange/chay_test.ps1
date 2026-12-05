# Chạy lại các test case hộp trắng của U158 (datetimerange) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U158.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_tt_datetimerange_units.py::test_datetimerange_different_day_uses_spaced_en_dash[end0]' `
    'Unit/whitebox/test_common_tt_datetimerange_units.py::test_datetimerange_renders_single_time_when_end_missing' `
    'Unit/whitebox/test_common_tt_datetimerange_units.py::test_datetimerange_returns_empty_when_both_missing' `
    'Unit/whitebox/test_common_tt_datetimerange_units.py::test_datetimerange_same_day_uses_en_dash_without_spaces'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U158 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
