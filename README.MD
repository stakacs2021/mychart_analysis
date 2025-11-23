# MyChart Data Export Tool

A tool to extract health data from Epic's MyChart patient portal and export it to machine-readable formats (CSV, JSON, PDF).

## Overview

This application allows users to:
1. Authenticate with their MyChart account (via Epic's OAuth2)
2. Retrieve their health data through Epic's FHIR API
3. Select specific data types to export
4. Download selected data as CSV, JSON, or PDF

## Development Plan

See [DEVELOPMENT_PLAN.md](./DEVELOPMENT_PLAN.md) for a detailed, step-by-step development plan broken down into 23 incremental, testable steps.

## Quick Reference

See [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) for Epic FHIR API quick links and common endpoints.

## Getting Started

1. Review the [Development Plan](./DEVELOPMENT_PLAN.md)
2. Start with Step 1: Project Initialization
3. Follow each step incrementally, testing as you go

## Technology Stack

- **Frontend**: TBD (React/Next.js recommended)
- **Backend**: Python/Flask
- **Authentication**: OAuth2 (Epic standard)
- **API**: Epic FHIR API

## Quick Start (Python)

1. **Set up Python environment:**
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Create `.env` file** in project root with your Epic API credentials

3. **Run the server:**
   ```bash
   python app.py
   ```

4. **Verify setup:**
   ```bash
   python test_setup.py
   ```

See [SETUP_PYTHON.md](./SETUP_PYTHON.md) for detailed setup instructions.

## Status

🚧 **In Development** - Following incremental development plan

## Resources

- [Epic FHIR API Documentation](https://fhir.epic.com/)
- [Epic Developer Portal](https://fhir.epic.com/Developer/Index)
- [FHIR R4 Specification](https://www.hl7.org/fhir/R4/)

## License

TBD
