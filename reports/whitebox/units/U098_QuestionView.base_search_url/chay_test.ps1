# Chạy lại các test case hộp trắng của U098 (QuestionView.base_search_url) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U098.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[obj3-query3-/orga/subs/?state=confirmed&question_5=]' `
    'Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[obj2-query2-/orga/subs/?state=accepted&state=confirmed&track=2&submission_type=3&question_5=]' `
    'Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[None-query0-None]' `
    'Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[obj4-query4-/orga/subs/?question_5=]' `
    'Unit/bo_test_c2/test_U098_QuestionView_base_search_url.py::test_question_view_base_search_url[obj5-query5-/orga/speakers/?question_7=]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U098 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
