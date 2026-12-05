# Chạy lại các test case hộp trắng của U085 (widget_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U085.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_agenda_widget_units.py::test_widget_data_raises_404_when_no_schedule_found' `
    'Unit/whitebox/test_agenda_widget_units.py::test_widget_data_wip_uses_wip_schedule_and_all_talks' `
    'Unit/whitebox/test_agenda_widget_units.py::test_widget_data_options_returns_cors_preflight' `
    'Unit/whitebox/test_agenda_widget_units.py::test_widget_data_raises_404_without_widget_permission' `
    'Unit/whitebox/test_agenda_widget_units.py::test_widget_data_wip_raises_404_without_orga_permission' `
    'Unit/whitebox/test_agenda_widget_units.py::test_widget_data_without_version_falls_back_to_current_schedule'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U085 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
