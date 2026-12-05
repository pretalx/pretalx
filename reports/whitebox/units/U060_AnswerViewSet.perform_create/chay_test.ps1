# Chạy lại các test case hộp trắng của U060 (AnswerViewSet.perform_create) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U060.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_existing_answer_logging[old-str-new-str-True]' `
    'Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_existing_answer_logging[same-str-same-str-False]' `
    'Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_variants_and_new_answer_logging[choices-data_extra0-opt-1]' `
    'Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_variants_and_new_answer_logging[file-data_extra3-file-obj]' `
    'Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_variants_and_new_answer_logging[multiple_choice-data_extra2-expected_value2]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U060 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
