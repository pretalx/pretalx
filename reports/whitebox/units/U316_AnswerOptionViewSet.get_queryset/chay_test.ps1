# Chạy lại các test case hộp trắng của U316 (AnswerOptionViewSet.get_queryset) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U316.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U316_AnswerOptionViewSet_get_queryset.py::test_answer_option_get_queryset[expanded1-expected_prefetches1]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U316 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
