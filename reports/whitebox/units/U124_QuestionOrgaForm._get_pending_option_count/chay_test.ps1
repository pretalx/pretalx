# Chạy lại các test case hộp trắng của U124 (QuestionOrgaForm._get_pending_option_count) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U124.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py::test_question_orga_form_get_pending_option_count[1-3-cleaned_data0-None-2]' `
    'Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py::test_question_orga_form_get_pending_option_count[1-4-cleaned_data3-None-4]' `
    'Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py::test_question_orga_form_get_pending_option_count[1-3-cleaned_data1-None-5]' `
    'Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py::test_question_orga_form_get_pending_option_count[1-4-cleaned_data5-formset5-1]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U124 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
