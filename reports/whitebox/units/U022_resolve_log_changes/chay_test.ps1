# Chạy lại các test case hộp trắng của U022 (resolve_log_changes) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U022.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U022_resolve_log_changes.py::test_resolve_log_changes_covers_all_key_and_field_branches' `
    'Unit/bo_test_c2/test_U022_resolve_log_changes.py::test_resolve_log_changes_returns_none_for_missing_data_changes_or_object'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U022 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
