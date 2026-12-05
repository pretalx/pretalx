# Chạy lại các test case hộp trắng của U014 (ScheduleData.data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U014.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_exporters_units.py::test_schedule_data_groups_sorts_and_filters_talks' `
    'Unit/whitebox/test_schedule_exporters_units.py::test_schedule_data_with_accepted_and_breaks_and_no_optional_flags'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U014 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
