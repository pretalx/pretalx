# Chạy lại các test case hộp trắng của U101 (get_line_parts) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U101.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U059_draw_dt_line.py::test_draw_dt_line_fills_idle_middle_room' `
    'Unit/bo_test_c2/test_U101_get_line_parts.py::test_get_line_parts_decision_branches[False-True-False-False-True-False-\u251c]' `
    'Unit/bo_test_c2/test_U101_get_line_parts.py::test_get_line_parts_decision_branches[True-False-False-False-False-False-None]' `
    'Unit/bo_test_c2/test_U101_get_line_parts.py::test_get_line_parts_decision_branches[True-False-False-False-False-True-\u2524]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U101 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
