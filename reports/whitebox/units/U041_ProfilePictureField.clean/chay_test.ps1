# Chạy lại các test case hộp trắng của U041 (ProfilePictureField.clean) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U041.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py::test_profile_picture_field_clean_upload_branches' `
    'Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py::test_profile_picture_field_clean_keep_and_remove_branches' `
    'Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py::test_profile_picture_field_clean_select_branches' `
    'Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py::test_profile_picture_field_clean_non_dict_and_unknown_action'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U041 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
