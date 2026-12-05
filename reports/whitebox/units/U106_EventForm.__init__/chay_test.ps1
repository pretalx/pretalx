# Chạy lại các test case hộp trắng của U106 (EventForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U106.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_event_forms_event_units.py::test_event_form_init_with_fonts_tracks_custom_domain_and_non_admin' `
    'Unit/whitebox/test_event_forms_event_units.py::test_event_form_init_without_fonts_tracks_featured_and_as_admin'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U106 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
