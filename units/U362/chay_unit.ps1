# Chạy đủ các bộ test của U362 (SubmitterAccessCodeTable.value_submission_types)
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "unit_U362.coverage"
Push-Location (Join-Path $root "kiemthu_tests")
try {
    Write-Host "=== Bộ test Phân hoạch ===" -ForegroundColor Cyan
    & $py -m pytest -c pytest.ini "Unit/bo_test_phan_hoach/test_U362_SubmitterAccessCodeTable_value_submission_types.py" --no-cov -q
    Write-Host "=== Bộ test Giá trị biên ===" -ForegroundColor Cyan
    & $py -m pytest -c pytest.ini "Unit/bo_test_bien/test_U362_SubmitterAccessCodeTable_value_submission_types.py" --no-cov -q
    Write-Host "=== Bộ test Cận biên ===" -ForegroundColor Cyan
    & $py -m pytest -c pytest.ini "Unit/bo_test_can_bien/test_U362_SubmitterAccessCodeTable_value_submission_types.py" --no-cov -q
    Write-Host "=== Bộ test Hộp trắng C2 ===" -ForegroundColor Cyan
    $env:COVERAGE_FILE = $data
    & $py -m pytest -c pytest.ini "Unit/bo_test_c2/test_U362_SubmitterAccessCodeTable_value_submission_types.py" --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 -q
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U362 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE -ErrorAction SilentlyContinue
}
