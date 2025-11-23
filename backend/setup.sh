#!/bin/bash
# Setup script for Python backend

echo "Setting up MyChart Data Export Tool - Backend"

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "Setup complete!"
echo ""
echo "To activate the virtual environment, run:"
echo "  source venv/bin/activate"
echo ""
echo "To run the server, run:"
echo "  python app.py"
echo ""
echo "Don't forget to create a .env file with your Epic API credentials!"

