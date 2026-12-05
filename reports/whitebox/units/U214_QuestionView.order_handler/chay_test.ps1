# Chạy lại các test case hộp trắng của U214 (QuestionView.order_handler) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U214.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_invalid_order_returns_400' `
    'Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_invalid_target_raises_404' `
    'Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_permission_denied' `
    'Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_reorders_and_returns_list' `
    'Unit/bo_test_c2/test_U214_QuestionView_order_handler.py::test_question_view_order_handler_without_order_returns_list'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U214 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
