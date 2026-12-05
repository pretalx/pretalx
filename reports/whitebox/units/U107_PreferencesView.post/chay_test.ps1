# Chạy lại các test case hộp trắng của U107 (PreferencesView.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U107.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_clears_empty_ordering_or_skips_none' `
    'Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_sets_columns_and_ordering' `
    'Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_validates_columns_and_ordering_types' `
    'Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_requires_table_name' `
    'Unit/bo_test_c2/test_U107_PreferencesView_post.py::test_preferences_view_post_reset'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U107 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
