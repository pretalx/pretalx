# Chạy lại các test case hộp trắng của U047 (ActionsColumn.render) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U047.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U047_ActionsColumn_render.py::test_actions_column_render_buttons_menu_and_divider' `
    'Unit/bo_test_c2/test_U047_ActionsColumn_render.py::test_actions_column_render_empty_and_no_pk' `
    'Unit/bo_test_c2/test_U047_ActionsColumn_render.py::test_actions_column_render_without_menu_items'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U047 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
