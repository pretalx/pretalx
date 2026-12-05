# Chạy lại các test case hộp trắng của U258 (AnswerCreateSerializer.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U258.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U258_AnswerCreateSerializer___init.py::test_answer_create_serializer_init_populates_querysets_with_event' `
    'Unit/bo_test_c2/test_U258_AnswerCreateSerializer___init.py::test_answer_create_serializer_init_returns_early_without_event[context0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U258 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
