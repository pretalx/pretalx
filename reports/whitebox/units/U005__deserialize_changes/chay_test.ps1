# Chạy lại các test case hộp trắng của U005 (_deserialize_changes) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U005.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_domain_changes_units.py::test_deserialize_changes_hydrates_and_skips_missing_records' `
    'Unit/whitebox/test_schedule_domain_changes_units.py::test_deserialize_changes_empty_payload'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U005 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
