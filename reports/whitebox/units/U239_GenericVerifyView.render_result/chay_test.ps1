# Chạy lại các test case hộp trắng của U239 (GenericVerifyView.render_result) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U239.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U239_GenericVerifyView_render_result.py::test_generic_verify_view_render_result_branches[None-verify-invalid-None]' `
    'Unit/bo_test_c2/test_U239_GenericVerifyView_render_result.py::test_generic_verify_view_render_result_branches[user0-change-None-new@example.com]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U239 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
