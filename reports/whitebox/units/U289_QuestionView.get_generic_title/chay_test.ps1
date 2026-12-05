# Chạy lại các test case hộp trắng của U289 (QuestionView.get_generic_title) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U289.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U289_QuestionView_get_generic_title.py::test_question_view_get_generic_title[None-create-New custom field]' `
    'Unit/bo_test_c2/test_U289_QuestionView_get_generic_title.py::test_question_view_get_generic_title[None-list-Custom fields]' `
    'Unit/bo_test_c2/test_U289_QuestionView_get_generic_title.py::test_question_view_get_generic_title[instance0-detail-T-Shirt]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U289 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
