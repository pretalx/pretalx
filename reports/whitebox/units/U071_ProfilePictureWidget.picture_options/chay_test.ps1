# Chạy lại các test case hộp trắng của U071 (ProfilePictureWidget.picture_options) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U071.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U071_ProfilePictureWidget_picture_options.py::test_profile_picture_widget_picture_options_lists_other_pictures' `
    'Unit/bo_test_c2/test_U071_ProfilePictureWidget_picture_options.py::test_profile_picture_widget_picture_options_without_user_or_upload_only'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U071 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
