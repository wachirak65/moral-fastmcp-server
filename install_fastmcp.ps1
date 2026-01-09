# Install FastMCP and dependencies
# สคริปต์ติดตั้ง FastMCP และ dependencies

Write-Host "🚀 Installing FastMCP Server Dependencies" -ForegroundColor Green
Write-Host "=" * 50

# Check Python
Write-Host "`n🐍 Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = py --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python not found. Please install Python first." -ForegroundColor Red
    exit 1
}

# Check pip
Write-Host "`n📦 Checking pip..." -ForegroundColor Yellow
try {
    $pipVersion = py -m pip --version 2>&1
    Write-Host "✅ pip found: $pipVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ pip not found. Please install pip first." -ForegroundColor Red
    exit 1
}

# Install FastMCP
Write-Host "`n⬇️ Installing FastMCP..." -ForegroundColor Yellow
try {
    py -m pip install fastmcp
    Write-Host "✅ FastMCP installed successfully" -ForegroundColor Green
} catch {
    Write-Host "❌ Failed to install FastMCP" -ForegroundColor Red
    Write-Host "Try: py -m pip install --upgrade pip" -ForegroundColor Yellow
    Write-Host "Then: py -m pip install fastmcp" -ForegroundColor Yellow
}

# Install additional dependencies
Write-Host "`n⬇️ Installing additional dependencies..." -ForegroundColor Yellow
try {
    py -m pip install pydantic typing-extensions
    Write-Host "✅ Additional dependencies installed" -ForegroundColor Green
} catch {
    Write-Host "⚠️ Some dependencies may not have installed correctly" -ForegroundColor Yellow
}

# Test installation
Write-Host "`n🧪 Testing installation..." -ForegroundColor Yellow
try {
    py -c "import fastmcp; print('FastMCP version:', fastmcp.__version__)"
    Write-Host "✅ FastMCP is working correctly" -ForegroundColor Green
} catch {
    Write-Host "❌ FastMCP installation test failed" -ForegroundColor Red
    Write-Host "You can still use the standalone demo: py standalone_demo.py" -ForegroundColor Yellow
}

# Test the server
Write-Host "`n🧪 Testing Moral FastMCP Server..." -ForegroundColor Yellow
try {
    py test_server.py
    Write-Host "✅ Server tests completed" -ForegroundColor Green
} catch {
    Write-Host "⚠️ Server tests had issues, but standalone demo should work" -ForegroundColor Yellow
}

Write-Host "`n🎉 Installation completed!" -ForegroundColor Green
Write-Host "`n📋 Next steps:" -ForegroundColor Cyan
Write-Host "  1. Test standalone demo: py standalone_demo.py" -ForegroundColor White
Write-Host "  2. Test FastMCP server: py my_server.py" -ForegroundColor White
Write-Host "  3. Run client example: py client_example.py" -ForegroundColor White
Write-Host "  4. Try integration: py integration_example.py" -ForegroundColor White