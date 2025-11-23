# Getting Started Guide

## Quick Start Checklist

Follow these steps to begin development:

### 1. Review the Plan
- [ ] Read [DEVELOPMENT_PLAN.md](./DEVELOPMENT_PLAN.md) thoroughly
- [ ] Understand the 23-step incremental approach
- [ ] Review [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) for API details

### 2. Set Up Your Environment

#### Choose Your Tech Stack
- **Option A**: JavaScript/TypeScript (Node.js + React/Next.js)
- **Option B**: Python (Flask/FastAPI + React frontend)
- **Option C**: Full-stack framework (Next.js with API routes)

#### Initial Setup
```bash
# If using Node.js
npm init -y

# If using Python
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install flask requests
```

### 3. Register with Epic

**Critical First Step**: You need Epic developer credentials before you can test anything.

1. Go to [Epic Developer Portal](https://fhir.epic.com/Developer/Index)
2. Create an account (if needed)
3. Register your application
4. Get your Client ID and Client Secret
5. Configure redirect URI (e.g., `http://localhost:3000/auth/callback`)
6. Note the API endpoints for your Epic instance

### 4. Create Environment File

Create a `.env` file in the project root:
```bash
EPIC_CLIENT_ID=your_actual_client_id
EPIC_CLIENT_SECRET=your_actual_client_secret
EPIC_AUTH_URL=https://fhir.epic.com/interconnect-fhir-oauth/oauth2/authorize
EPIC_TOKEN_URL=https://fhir.epic.com/interconnect-fhir-oauth/oauth2/token
EPIC_FHIR_BASE_URL=https://fhir.epic.com/interconnect-fhir-oauth/api/FHIR/R4
EPIC_REDIRECT_URI=http://localhost:3000/auth/callback
PORT=3000
SESSION_SECRET=your_random_secret
```

### 5. Start with Step 1

Begin with **Step 1: Project Initialization** from the development plan:
- Create your project structure
- Set up version control
- Initialize your chosen framework

### 6. Test Incrementally

After each step:
1. ✅ Test the specific functionality
2. ✅ Verify it works with previous steps
3. ✅ Document any issues in [PROGRESS_TRACKER.md](./PROGRESS_TRACKER.md)
4. ✅ Move to next step only when current step is working

## Important Notes

### Epic Sandbox
- Epic provides a **sandbox environment** for testing
- Use this before trying with real MyChart accounts
- Sandbox URLs may differ from production

### OAuth Flow
The authentication flow works like this:
1. User clicks "Login with MyChart"
2. Redirect to Epic authorization page
3. User logs in and authorizes your app
4. Epic redirects back with authorization code
5. Exchange code for access token
6. Use access token for API calls

### Testing Strategy
- **Step 4-6**: Test OAuth flow manually first
- **Step 7-10**: Test with sandbox data
- **Step 11-17**: Test with your own MyChart data
- **Step 18-23**: Polish and production readiness

## Common Pitfalls to Avoid

1. **Skipping Steps**: Don't jump ahead - each step builds on the previous
2. **Not Testing**: Test after every step, not at the end
3. **Hardcoding Values**: Use environment variables from the start
4. **Ignoring Errors**: Handle errors early, they'll compound later
5. **Forgetting Pagination**: FHIR APIs return paginated results

## Getting Help

### Resources
- [Epic FHIR Documentation](https://fhir.epic.com/)
- [FHIR R4 Specification](https://www.hl7.org/fhir/R4/)
- Epic Developer Support (if available)

### When Stuck
1. Check the [QUICK_REFERENCE.md](./QUICK_REFERENCE.md)
2. Review Epic API documentation
3. Test in Epic sandbox first
4. Check FHIR specification for resource structures
5. Document the issue in PROGRESS_TRACKER.md

## Next Steps

1. ✅ Read this guide
2. ✅ Review DEVELOPMENT_PLAN.md
3. ✅ Set up development environment
4. ✅ Register with Epic Developer Portal
5. ✅ Start Step 1: Project Initialization

Good luck! 🚀

