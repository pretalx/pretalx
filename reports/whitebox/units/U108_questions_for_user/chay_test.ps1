# Chạy lại các test case hộp trắng của U108 (questions_for_user) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U108.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms4-False-False-default]' `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms0-True-True-all_objects]' `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms1-True-False-default]' `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms2-False-False-all_objects]' `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms3-False-False-all_objects]' `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[True-perms5-False-False-default]' `
    'Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_returns_none_without_permissions'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U108 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
