# Chạy lại các test case hộp trắng của U059 (draw_dt_line) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U059.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_ascii_units.py::test_draw_dt_line_fills_idle_middle_room' `
    'Unit/whitebox/test_ascii_units.py::test_draw_dt_line_handles_running_and_ending_events_in_other_rooms' `
    'Unit/whitebox/test_ascii_units.py::test_draw_grid_for_day_renders_talk_schedule' `
    'Unit/whitebox/test_ascii_units.py::test_draw_dt_line_single_room_states[False-False-False-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U059 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
