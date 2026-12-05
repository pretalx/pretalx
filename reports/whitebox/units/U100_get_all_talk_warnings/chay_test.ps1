# Chạy lại các test case hộp trắng của U100 (get_all_talk_warnings) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U100.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_all_talk_warnings_full_scan_and_filtered_scan' `
    'Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_all_talk_warnings_empty_talks'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U100 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
