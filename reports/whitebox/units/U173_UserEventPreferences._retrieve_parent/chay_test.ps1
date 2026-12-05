# Chạy lại các test case hộp trắng của U173 (UserEventPreferences._retrieve_parent) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U173.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py::test_retrieve_parent_creates_missing_intermediate_dicts_when_create_true' `
    'Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py::test_retrieve_parent_raises_type_error_for_leaf_node_with_create' `
    'Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py::test_retrieve_parent_returns_none_for_leaf_node_without_create' `
    'Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py::test_retrieve_parent_returns_none_for_missing_intermediate_without_create'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U173 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
