# PowerShell script to test API endpoints

Write-Host "Testing Hospital Scheduler API Endpoints" -ForegroundColor Green
Write-Host ""

# Test 1: Health Check
Write-Host "1. Testing /healthz endpoint..." -ForegroundColor Yellow
try {
    $response = Invoke-RestMethod -Uri "http://localhost/healthz" -Method Get
    Write-Host "   Status: OK" -ForegroundColor Green
    Write-Host "   Response: $($response | ConvertTo-Json)" -ForegroundColor Cyan
} catch {
    Write-Host "   Error: $_" -ForegroundColor Red
}

Write-Host ""

# Test 2: Prediction
Write-Host "2. Testing /predict endpoint..." -ForegroundColor Yellow
$body = @{
    weekday = 0
    entry_hour = 9
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://localhost/predict" -Method Post -Body $body -ContentType "application/json"
    Write-Host "   Status: OK" -ForegroundColor Green
    Write-Host "   Predicted waiting time: $($response.predicted_waiting_time_minutes) minutes" -ForegroundColor Cyan
    Write-Host "   Model used: $($response.model_used)" -ForegroundColor Cyan
} catch {
    Write-Host "   Error: $_" -ForegroundColor Red
}

Write-Host ""

# Test 3: Prediction with all fields
Write-Host "3. Testing /predict with all fields..." -ForegroundColor Yellow
$bodyFull = @{
    weekday = 1
    entry_hour = 14
    financialclass = "Insurance A"
    doctortype = "Cardiologist"
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://localhost/predict" -Method Post -Body $bodyFull -ContentType "application/json"
    Write-Host "   Status: OK" -ForegroundColor Green
    Write-Host "   Predicted waiting time: $($response.predicted_waiting_time_minutes) minutes" -ForegroundColor Cyan
    Write-Host "   Model used: $($response.model_used)" -ForegroundColor Cyan
} catch {
    Write-Host "   Error: $_" -ForegroundColor Red
}

Write-Host ""
Write-Host "All tests completed!" -ForegroundColor Green

