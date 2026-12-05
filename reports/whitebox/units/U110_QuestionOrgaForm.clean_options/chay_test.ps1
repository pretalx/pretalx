# Chạy lại các test case hộp trắng của U110 (QuestionOrgaForm.clean_options) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U110.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U110_QuestionOrgaForm_clean_options.py::test_question_orga_form_clean_options_falls_back_to_lines[First\n\n  Second  \n-expected2]' `
    'Unit/bo_test_c2/test_U110_QuestionOrgaForm_clean_options.py::test_question_orga_form_clean_options_none'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U110 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
