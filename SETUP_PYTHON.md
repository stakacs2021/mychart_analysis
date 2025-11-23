# Python Setup Instructions

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Quick Setup

### 1. Create Virtual Environment

**macOS/Linux:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```cmd
cd backend
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Or use the setup script:

**macOS/Linux:**
```bash
cd backend
chmod +x setup.sh
./setup.sh
```

**Windows:**
```cmd
cd backend
setup.bat
```

### 3. Create Environment File

Create a `.env` file in the project root (not in backend/):

```bash
# Copy from .env.example and fill in your values
cp .env.example .env
```

Then edit `.env` with your Epic API credentials.

### 4. Test the Setup

```bash
cd backend
python app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
```

Visit `http://localhost:5000` in your browser - you should see a JSON response with status "ok".

## Project Structure

```
backend/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── config/
│   └── epic.py          # Epic API configuration
├── routes/               # API routes (to be created)
├── utils/                # Utility functions (to be created)
└── tests/                # Tests (to be created)
```

## Running the Server

```bash
cd backend
source venv/bin/activate  # Activate virtual environment
python app.py
```

The server will run on `http://localhost:5000` by default.

## Development Tips

1. **Always activate virtual environment** before working
2. **Use `.env` file** for configuration (never commit it!)
3. **Test incrementally** after each step
4. **Check logs** in the terminal for debugging

## Troubleshooting

### Import Errors
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt` again

### Port Already in Use
- Change `PORT` in `.env` file
- Or kill the process using port 5000

### Module Not Found
- Check you're in the `backend/` directory
- Verify virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

