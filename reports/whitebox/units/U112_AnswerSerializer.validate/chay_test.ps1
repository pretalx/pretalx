# Chạy lại các test case hộp trắng của U112 (AnswerSerializer.validate) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U112.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U112_AnswerSerializer_validate.py::test_answer_serializer_validate_file_allowed_extension' `
    'Unit/bo_test_c2/test_U112_AnswerSerializer_validate.py::test_answer_serializer_validate_multiple_valid_options' `
    'Unit/bo_test_c2/test_U112_AnswerSerializer_validate.py::test_answer_serializer_validate_file_disallowed_extension_raises'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U112 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
