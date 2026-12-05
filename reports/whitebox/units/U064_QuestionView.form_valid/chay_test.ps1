# Chạy lại các test case hộp trắng của U064 (QuestionView.form_valid) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U064.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_cfp_units.py::test_question_view_form_valid_creates_and_saves_options' `
    'Unit/whitebox/test_orga_views_cfp_units.py::test_question_view_form_valid_updates_without_saving_options' `
    'Unit/whitebox/test_orga_views_cfp_units.py::test_question_view_form_valid_non_choice_variant' `
    'Unit/whitebox/test_orga_views_cfp_units.py::test_question_view_form_valid_rejects_invalid_formset' `
    'Unit/whitebox/test_orga_views_cfp_units.py::test_question_view_form_valid_rejects_options_file_and_changed_formset'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U064 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
