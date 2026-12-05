# Chạy lại các test case hộp trắng của U237 (detect_markdown) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U237.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_tt_history_units.py::test_change_row_localized_dict_diffs'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U237 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
