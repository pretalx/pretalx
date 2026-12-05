# Chạy lại các test case hộp trắng của U302 (get_full_notifications) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U302.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_domain_notifications_units.py::test_get_full_notifications_filters_scheduled_talks_for_speaker' `
    'Unit/whitebox/test_schedule_domain_notifications_units.py::test_get_full_notifications_returns_empty_without_schedule_or_speaker[None-speaker0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U302 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
