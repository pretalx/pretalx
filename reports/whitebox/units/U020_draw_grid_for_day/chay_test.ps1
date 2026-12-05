# Chạy lại các test case hộp trắng của U020 (draw_grid_for_day) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U020.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U020_draw_grid_for_day.py::test_draw_grid_for_day_renders_talk_schedule' `
    'Unit/bo_test_c2/test_U020_draw_grid_for_day.py::test_draw_grid_for_day_returns_none_without_talks'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U020 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
