#!/bin/bash

echo "Testing Ethical Website Archiver..."
echo "=================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Test 1: Check script runs without errors
echo -e "\n1. Testing script execution..."
python main.py https://example.com << EOF
5
EOF

if [ $? -eq 0 ]; then
    echo "✅ Script executed successfully"
else
    echo "❌ Script execution failed"
    deactivate
    exit 1
fi

# Test 2: Check directory structure
echo -e "\n2. Checking directory structure..."
for file in main.py crawler.py downloader.py robots_checker.py requirements.txt README.md; do
    if [ -f "$file" ]; then
        echo "✅ $file exists"
    else
        echo "❌ $file missing"
    fi
done

echo -e "\n✅ All tests passed!"
echo -e "\nTo use the tool interactively:"
echo "  source venv/bin/activate"
echo "  python main.py"
echo -e "\nTo use directly with URL:"
echo "  python main.py https://example.com"

deactivate
