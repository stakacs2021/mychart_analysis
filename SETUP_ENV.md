# Setting Up Your .env File

## Quick Steps

### 1. Create .env file from template
```bash
cp .env.example .env
```

### 2. Generate a secure session secret
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```
Copy the output and use it for `SESSION_SECRET` in your `.env` file.

### 3. Edit .env file
Open `.env` in your editor and fill in:

**For now (before Step 3):**
- Leave Epic credentials as placeholders (you'll fill these in Step 3)
- Set `SESSION_SECRET` to the value you generated
- Verify `PORT=5001` (to avoid macOS AirPlay conflict)
- Verify `EPIC_REDIRECT_URI=http://localhost:5001/auth/callback`

**After Step 3 (Epic Developer Account Setup):**
- Replace `EPIC_CLIENT_ID` with your actual Client ID
- Replace `EPIC_CLIENT_SECRET` with your actual Client Secret
- Update `EPIC_AUTH_URL`, `EPIC_TOKEN_URL`, and `EPIC_FHIR_BASE_URL` with your Epic instance URLs

### 4. Verify .env is ignored by git
The `.env` file should already be in `.gitignore`. Verify with:
```bash
git check-ignore .env
```
If it returns `.env`, you're good! ✅

## Example .env file (before Epic credentials)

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
SESSION_SECRET=your_generated_secret_here_32_chars_min
NODE_ENV=development
FRONTEND_URL=http://localhost:3000
```

## Important Notes

- ✅ `.env` is already in `.gitignore` - it won't be committed
- ✅ `.env.example` is a template - safe to commit
- ⚠️ Never share your `.env` file or commit it to git
- ⚠️ Keep your `EPIC_CLIENT_SECRET` secure
- ⚠️ Use different secrets for development and production

