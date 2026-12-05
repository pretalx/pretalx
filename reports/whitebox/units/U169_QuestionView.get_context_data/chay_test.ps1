# Chạy lại các test case hộp trắng của U169 (QuestionView.get_context_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U169.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py::test_question_view_get_context_data_detail_with_object' `
    'Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py::test_question_view_get_context_data_list_without_object[False]' `
    'Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py::test_question_view_get_context_data_list_without_object[True]' `
    'Unit/bo_test_c2/test_U169_QuestionView_get_context_data.py::test_question_view_get_context_data_update_with_object_non_detail'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U169 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
