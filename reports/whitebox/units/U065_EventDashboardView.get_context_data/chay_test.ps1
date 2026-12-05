# Chạy lại các test case hộp trắng của U065 (EventDashboardView.get_context_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U065.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_dashboard_units.py::test_dashboard_get_context_data_during_event[date_from0-date_to0-True]' `
    'Unit/whitebox/test_orga_views_dashboard_units.py::test_dashboard_get_context_data_before_event_with_talks_and_speakers' `
    'Unit/whitebox/test_orga_views_dashboard_units.py::test_dashboard_get_context_data_after_event_no_talks_no_submissions' `
    'Unit/whitebox/test_orga_views_dashboard_units.py::test_dashboard_get_context_data_during_event[date_from1-date_to1-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U065 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
