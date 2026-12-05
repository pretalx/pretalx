# Chạy lại các test case hộp trắng của U123 (QuestionAnswerFilter.filter) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U123.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U123_QuestionAnswerFilter_filter.py::test_question_answer_filter_concrete_with_options' `
    'Unit/bo_test_c2/test_U123_QuestionAnswerFilter_filter.py::test_question_answer_filter_answered_and_unanswered_sentinels' `
    'Unit/bo_test_c2/test_U123_QuestionAnswerFilter_filter.py::test_question_answer_filter_concrete_without_options'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U123 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
