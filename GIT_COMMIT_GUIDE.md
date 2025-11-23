# Git Commit Guide

## Step-by-Step: Setting Up .env and Committing to GitHub

### Part 1: Set Up .env File

#### Step 1.1: Create .env file
```bash
# From project root
touch .env
```

#### Step 1.2: Generate a secure session secret
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```
Copy the output - you'll use this for `SESSION_SECRET`.

#### Step 1.3: Add content to .env
Open `.env` in your editor and add:

```bash
# Epic OAuth Configuration (to be filled in Step 3)
EPIC_CLIENT_ID=placeholder_will_fill_in_step_3
EPIC_CLIENT_SECRET=placeholder_will_fill_in_step_3
EPIC_AUTH_URL=https://fhir.epic.com/interconnect-fhir-oauth/oauth2/authorize
EPIC_TOKEN_URL=https://fhir.epic.com/interconnect-fhir-oauth/oauth2/token
EPIC_FHIR_BASE_URL=https://fhir.epic.com/interconnect-fhir-oauth/api/FHIR/R4
EPIC_REDIRECT_URI=http://localhost:5001/auth/callback

# Server Configuration
PORT=5001
SESSION_SECRET=<paste_your_generated_secret_here>
NODE_ENV=development
FRONTEND_URL=http://localhost:3000
```

Replace `<paste_your_generated_secret_here>` with the secret you generated.

#### Step 1.4: Verify .env is ignored
```bash
git check-ignore .env
```
Should return: `.env` ✅

---

### Part 2: Commit Changes to GitHub

#### Step 2.1: Check current status
```bash
git status
```

#### Step 2.2: Add all files (except .env - it's ignored)
```bash
git add .
```

#### Step 2.3: Verify what will be committed
```bash
git status
```
Make sure `.env` is NOT in the list of files to be committed.

#### Step 2.4: Commit with a descriptive message
```bash
git commit -m "Step 1: Project initialization - Python/Flask backend setup

- Created Flask backend structure
- Added requirements.txt with dependencies
- Set up Epic API configuration
- Created setup scripts and test utilities
- Added comprehensive documentation
- Configured default port to 5001 (avoid macOS AirPlay conflict)"
```

#### Step 2.5: Push to GitHub
```bash
git push origin testgettingmychartdata
```

---

## Quick Command Summary

```bash
# 1. Create .env
touch .env

# 2. Generate secret
python3 -c "import secrets; print(secrets.token_urlsafe(32))"

# 3. Edit .env (add content from Step 1.3 above)

# 4. Verify .env is ignored
git check-ignore .env

# 5. Add and commit
git add .
git status  # Verify .env is NOT listed
git commit -m "Step 1: Project initialization - Python/Flask backend setup"
git push origin testgettingmychartdata
```

---

## What Gets Committed

✅ **Will be committed:**
- All Python code (`backend/`)
- Documentation files (`*.md`)
- Configuration templates
- `.gitignore`
- Project structure

❌ **Will NOT be committed (protected by .gitignore):**
- `.env` file (your secrets)
- `epicaggregator/` (virtual environment)
- `__pycache__/` (Python cache)
- Other sensitive/temporary files

---

## Troubleshooting

### If .env shows up in git status:
```bash
# Remove it from staging
git restore --staged .env

# Verify it's in .gitignore
cat .gitignore | grep .env
```

### If you need to update .gitignore:
```bash
# Make sure .env is in .gitignore
echo ".env" >> .gitignore
git add .gitignore
```

