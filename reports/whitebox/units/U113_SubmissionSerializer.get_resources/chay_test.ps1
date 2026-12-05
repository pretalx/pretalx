# Chạy lại các test case hộp trắng của U113 (SubmissionSerializer.get_resources) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U113.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U113_SubmissionSerializer_get_resources.py::test_submission_serializer_get_resources_filters_sorts_and_returns_pks[False-expected_pks1]' `
    'Unit/bo_test_c2/test_U113_SubmissionSerializer_get_resources.py::test_submission_serializer_get_resources_uses_expanded_serializer'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U113 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
