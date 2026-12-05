# Chạy lại các test case hộp trắng của U387 (Schedule.previous_schedule) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U387.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U387_Schedule_previous_schedule.py::test_previous_schedule_with_published_filters_earlier' `
    'Unit/bo_test_c2/test_U387_Schedule_previous_schedule.py::test_previous_schedule_without_published_skips_published_filter'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U387 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
