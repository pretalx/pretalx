# Chạy lại các test case hộp trắng của U312 (draw_ascii_schedule) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U312.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U312_draw_ascii_schedule.py::test_draw_ascii_schedule_selects_output_renderer[list-list output]' `
    'Unit/bo_test_c2/test_U312_draw_ascii_schedule.py::test_draw_ascii_schedule_selects_output_renderer[table-grid output]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U312 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
