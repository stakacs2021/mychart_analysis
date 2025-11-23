# Recommended Project Structure

```
mycharttool/
├── README.md
├── DEVELOPMENT_PLAN.md
├── QUICK_REFERENCE.md
├── .gitignore
├── .env.example                    # Template for environment variables
│
├── frontend/                       # Frontend application
│   ├── package.json
│   ├── src/
│   │   ├── components/
│   │   │   ├── Login.jsx
│   │   │   ├── DataSelector.jsx
│   │   │   ├── DataPreview.jsx
│   │   │   └── ExportButton.jsx
│   │   ├── services/
│   │   │   └── api.js             # API client
│   │   ├── utils/
│   │   │   ├── csvExport.js
│   │   │   ├── jsonExport.js
│   │   │   └── fhirParser.js
│   │   ├── App.jsx
│   │   └── index.js
│   └── public/
│
├── backend/                        # Backend server
│   ├── package.json (or requirements.txt)
│   ├── server.js (or app.py)
│   ├── routes/
│   │   ├── auth.js                # OAuth routes
│   │   └── api.js                 # FHIR proxy routes
│   ├── middleware/
│   │   └── auth.js                # Token validation
│   ├── utils/
│   │   ├── fhirClient.js          # FHIR API client
│   │   └── tokenManager.js        # Token refresh logic
│   └── config/
│       └── epic.js                # Epic API configuration
│
├── docs/                           # Documentation
│   ├── API_RESEARCH.md
│   ├── AUTHENTICATION.md
│   └── TESTING.md
│
└── tests/                          # Tests
    ├── unit/
    └── integration/
```

## Environment Variables (.env)

```bash
# Epic OAuth Configuration
EPIC_CLIENT_ID=your_client_id
EPIC_CLIENT_SECRET=your_client_secret
EPIC_AUTH_URL=https://fhir.epic.com/interconnect-fhir-oauth/oauth2/authorize
EPIC_TOKEN_URL=https://fhir.epic.com/interconnect-fhir-oauth/oauth2/token
EPIC_FHIR_BASE_URL=https://fhir.epic.com/interconnect-fhir-oauth/api/FHIR/R4
EPIC_REDIRECT_URI=http://localhost:3000/auth/callback

# Server Configuration
PORT=3000
SESSION_SECRET=your_session_secret
NODE_ENV=development

# Frontend URL
FRONTEND_URL=http://localhost:3001
```

## Key Files to Create

### Backend Entry Point
- `backend/server.js` or `backend/app.py` - Main server file

### Frontend Entry Point
- `frontend/src/App.jsx` - Main React component

### Configuration
- `.env` - Environment variables (never commit!)
- `.env.example` - Template for environment variables

### Documentation
- `docs/API_RESEARCH.md` - Your findings about Epic API
- `docs/AUTHENTICATION.md` - OAuth flow documentation

## Notes

- Keep sensitive data in `.env` (add to `.gitignore`)
- Use separate folders for frontend/backend if using different languages
- Consider monorepo structure if using same language (e.g., Next.js with API routes)

