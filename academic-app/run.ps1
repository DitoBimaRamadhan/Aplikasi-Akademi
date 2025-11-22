# Check if Python is installed
if (Get-Command python -ErrorAction SilentlyContinue) {
    Write-Host "Python is installed..." -ForegroundColor Green
} else {
    Write-Host "Python is not installed. Please install Python first." -ForegroundColor Red
    exit 1
}

# Check if virtual environment exists
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
.\venv\Scripts\Activate

# Install requirements if needed
if (Test-Path "requirements.txt") {
    Write-Host "Installing requirements..." -ForegroundColor Yellow
    pip install -r requirements.txt
}

# Run the application
Write-Host "Starting the application..." -ForegroundColor Green
python src\main.py

# Deactivate virtual environment when done
deactivate