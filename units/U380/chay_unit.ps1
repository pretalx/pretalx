# Chạy đủ các bộ test của U380 (SubmissionDelete.action_object_name)
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "unit_U380.coverage"
Push-Location (Join-Path $root "kiemthu_tests")
try {
    Write-Host "=== Bộ test Phân hoạch ===" -ForegroundColor Cyan
    & $py -m pytest -c pytest.ini "Unit/bo_test_phan_hoach/test_U380_SubmissionDelete_action_object_name.py" --no-cov -q
    Write-Host "=== Bộ test Hộp trắng C2 ===" -ForegroundColor Cyan
    $env:COVERAGE_FILE = $data
    & $py -m pytest -c pytest.ini "Unit/bo_test_c2/test_U380_SubmissionDelete_action_object_name.py" --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 -q
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U380 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE -ErrorAction SilentlyContinue
}
