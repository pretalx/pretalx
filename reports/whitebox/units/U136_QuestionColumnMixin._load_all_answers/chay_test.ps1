# Chạy lại các test case hộp trắng của U136 (QuestionColumnMixin._load_all_answers) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U136.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U136_QuestionColumnMixin__load_all_answers.py::test_question_column_mixin_load_all_answers_populates_and_handles_zero_answers' `
    'Unit/bo_test_c2/test_U136_QuestionColumnMixin__load_all_answers.py::test_question_column_mixin_load_all_answers_empty_records'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U136 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
