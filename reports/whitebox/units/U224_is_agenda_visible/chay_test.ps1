# Chạy lại các test case hộp trắng của U224 (is_agenda_visible) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U224.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U224_is_agenda_visible.py::test_is_agenda_visible_branches[True-False-True-False]' `
    'Unit/bo_test_c2/test_U224_is_agenda_visible.py::test_is_agenda_visible_branches[False-True-True-False]' `
    'Unit/bo_test_c2/test_U224_is_agenda_visible.py::test_is_agenda_visible_branches[True-True-False-False]' `
    'Unit/bo_test_c2/test_U224_is_agenda_visible.py::test_is_agenda_visible_when_wrapped_object_has_no_event'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U224 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
