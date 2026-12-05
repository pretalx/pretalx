# Chạy lại các test case hộp trắng của U140 (post_create_event) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U140.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_event_domain_event_units.py::test_post_create_event_skips_optional_branches_and_existing_rights' `
    'Unit/whitebox/test_event_domain_event_units.py::test_post_create_event_with_all_options_and_no_control_rights'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U140 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
