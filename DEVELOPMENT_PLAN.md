# MyChart Data Export Tool - Development Plan

## Overview
Build an application that allows users to authenticate with MyChart (Epic), retrieve their health data, select specific datasets, and export to CSV/JSON/PDF formats.

## Technology Stack Recommendations
- **Frontend**: React or Next.js (for UI)
- **Backend**: Node.js/Express or Python/Flask (for API proxy and OAuth handling)
- **Authentication**: OAuth2 (Epic's standard)
- **API**: Epic FHIR API

---

## Phase 1: Project Setup & Research (Steps 1-3)

### Step 1: Project Initialization
**Goal**: Set up basic project structure
- [ ] Initialize project (npm/pip)
- [ ] Create folder structure (frontend/, backend/, docs/)
- [ ] Set up version control
- [ ] Create basic README
- [ ] Set up .gitignore

**Test**: Verify project structure is created correctly

### Step 2: Research Epic FHIR API
**Goal**: Understand API requirements and endpoints
- [ ] Review Epic FHIR API documentation
- [ ] Identify required OAuth2 scopes
- [ ] List available FHIR resources (Patient, Observation, Condition, MedicationStatement, etc.)
- [ ] Document authentication flow
- [ ] Note any rate limits or restrictions

**Test**: Document findings in `docs/API_RESEARCH.md`

### Step 3: Epic Developer Account Setup
**Goal**: Register application with Epic
- [ ] Create Epic developer account (if needed)
- [ ] Register application to get Client ID and Client Secret
- [ ] Configure OAuth redirect URIs
- [ ] Document credentials (store securely, use environment variables)

**Test**: Verify you can access Epic's developer portal

---

## Phase 2: Authentication Foundation (Steps 4-6)

### Step 4: Basic OAuth2 Flow - Backend
**Goal**: Implement OAuth2 authorization code flow
- [ ] Create backend server (Express/Flask)
- [ ] Set up OAuth2 endpoints:
  - `/auth/login` - Redirects to Epic authorization
  - `/auth/callback` - Handles OAuth callback
  - `/auth/token` - Exchanges code for access token
- [ ] Store tokens securely (session or JWT)
- [ ] Add error handling

**Test**: Manual test - should redirect to Epic login page

### Step 5: Token Management
**Goal**: Handle token refresh and storage
- [ ] Implement token refresh logic
- [ ] Store tokens securely (encrypted or secure session)
- [ ] Add token expiration handling
- [ ] Create token validation utility

**Test**: Verify tokens are stored and can be refreshed

### Step 6: Authentication UI
**Goal**: Create login interface
- [ ] Create simple login page
- [ ] Add "Login with MyChart" button
- [ ] Handle authentication state
- [ ] Display login status/logout option

**Test**: Click button → redirects to Epic → returns with token

---

## Phase 3: Basic Data Retrieval (Steps 7-10)

### Step 7: FHIR API Client - Patient Info
**Goal**: Retrieve basic patient information
- [ ] Create FHIR API client utility
- [ ] Implement function to fetch Patient resource
- [ ] Parse and display patient name, DOB, ID
- [ ] Add error handling for API calls

**Test**: After login, display patient name on screen

### Step 8: List Available Resources
**Goal**: Discover what data types are available
- [ ] Create function to query FHIR capabilities endpoint
- [ ] List all available resource types
- [ ] Display available data categories in UI
- [ ] Add loading states

**Test**: Show list of available data types (e.g., "Lab Results", "Medications", "Conditions")

### Step 9: Retrieve Single Resource Type
**Goal**: Fetch one type of data (e.g., Observations)
- [ ] Implement function to fetch Observations
- [ ] Handle pagination (FHIR uses Bundle resources)
- [ ] Parse and structure data
- [ ] Display in simple list/table

**Test**: After selecting "Lab Results", show list of lab results

### Step 10: Handle Pagination
**Goal**: Retrieve all data across multiple pages
- [ ] Implement pagination logic for FHIR Bundles
- [ ] Follow `next` links in Bundle responses
- [ ] Aggregate all results
- [ ] Add progress indicator

**Test**: Verify all data is retrieved, not just first page

---

## Phase 4: Data Selection UI (Steps 11-13)

### Step 11: Data Category Selection
**Goal**: Let users choose which data types to export
- [ ] Create checkbox list of available resource types
- [ ] Store selected categories in state
- [ ] Add "Select All" / "Deselect All" options
- [ ] Show count of available records per category

**Test**: Select/deselect categories, verify state updates

### Step 12: Data Preview
**Goal**: Show sample data before export
- [ ] Create preview component
- [ ] Display sample rows from selected categories
- [ ] Show data structure/schema
- [ ] Add expand/collapse for details

**Test**: Select category → see preview of data

### Step 13: Data Filtering (Optional Enhancement)
**Goal**: Allow filtering by date range or other criteria
- [ ] Add date range picker
- [ ] Implement filtering logic
- [ ] Apply filters to data retrieval
- [ ] Update preview with filtered results

**Test**: Set date range → only retrieve data in that range

---

## Phase 5: Export Functionality (Steps 14-17)

### Step 14: CSV Export - Basic
**Goal**: Export single resource type to CSV
- [ ] Create CSV conversion utility
- [ ] Flatten FHIR resources to CSV rows
- [ ] Handle nested data structures
- [ ] Generate downloadable CSV file
- [ ] Test with one resource type (e.g., Observations)

**Test**: Export one category → download CSV → open in Excel

### Step 15: CSV Export - Multiple Resources
**Goal**: Export multiple selected categories
- [ ] Combine multiple resource types into single CSV
- [ ] Add resource type column to distinguish data
- [ ] Handle different schemas across resources
- [ ] Create separate CSV files per resource type (or combined)

**Test**: Select multiple categories → export → verify all data included

### Step 16: JSON Export
**Goal**: Export data as JSON
- [ ] Create JSON export function
- [ ] Preserve FHIR structure or flatten (user choice)
- [ ] Format JSON nicely (pretty print)
- [ ] Add download functionality

**Test**: Export to JSON → verify structure is valid

### Step 17: PDF Export (Optional)
**Goal**: Generate PDF reports
- [ ] Choose PDF library (e.g., pdfkit, jsPDF)
- [ ] Design PDF template
- [ ] Convert data to PDF format
- [ ] Add formatting (tables, headers, etc.)

**Test**: Export to PDF → verify readable format

---

## Phase 6: UI Polish & Error Handling (Steps 18-20)

### Step 18: Error Handling & User Feedback
**Goal**: Handle errors gracefully
- [ ] Add error boundaries
- [ ] Display user-friendly error messages
- [ ] Handle API rate limits
- [ ] Add retry logic for failed requests
- [ ] Show loading states for all async operations

**Test**: Simulate errors → verify user sees helpful messages

### Step 19: UI/UX Improvements
**Goal**: Make interface user-friendly
- [ ] Improve styling and layout
- [ ] Add progress indicators for data fetching
- [ ] Show export progress
- [ ] Add success notifications
- [ ] Improve mobile responsiveness

**Test**: Use app end-to-end → verify smooth experience

### Step 20: Data Validation & Testing
**Goal**: Ensure data integrity
- [ ] Validate exported data matches source
- [ ] Test with various data types
- [ ] Handle edge cases (empty data, special characters)
- [ ] Add unit tests for critical functions
- [ ] Test with real MyChart account

**Test**: Compare exported CSV with MyChart web view

---

## Phase 7: Security & Compliance (Steps 21-22)

### Step 21: Security Hardening
**Goal**: Protect sensitive health data
- [ ] Ensure HTTPS in production
- [ ] Secure token storage
- [ ] Add session timeout
- [ ] Implement CSRF protection
- [ ] Review and secure all API endpoints
- [ ] Add input validation

**Test**: Security audit checklist

### Step 22: HIPAA Considerations
**Goal**: Understand compliance requirements
- [ ] Review HIPAA requirements for health data apps
- [ ] Document data handling procedures
- [ ] Add privacy policy
- [ ] Consider data encryption at rest
- [ ] Add audit logging (optional)

**Test**: Review compliance checklist

---

## Phase 8: Deployment (Step 23)

### Step 23: Deployment Preparation
**Goal**: Deploy application
- [ ] Set up production environment
- [ ] Configure environment variables
- [ ] Set up hosting (Vercel, Heroku, AWS, etc.)
- [ ] Update OAuth redirect URIs for production
- [ ] Test in production environment
- [ ] Set up monitoring/logging

**Test**: Deploy → test full flow in production

---

## Testing Strategy

### After Each Step:
1. **Unit Test**: Test the specific functionality
2. **Integration Test**: Test with previous steps
3. **Manual Test**: Use real MyChart account (if available)

### Key Test Points:
- ✅ Authentication flow works end-to-end
- ✅ Can retrieve patient data
- ✅ Can select multiple data types
- ✅ CSV export matches source data
- ✅ Handles errors gracefully
- ✅ Works with various data volumes

---

## Notes & Considerations

### Important:
- **Epic FHIR Sandbox**: Epic provides a sandbox environment for testing - use this before production
- **Rate Limits**: Be aware of API rate limits and implement throttling if needed
- **FHIR Version**: Confirm which FHIR version Epic uses (likely R4)
- **Patient Authorization**: Users must authorize your app - this is handled by OAuth flow

### Common FHIR Resources to Export:
- Patient (demographics)
- Observation (lab results, vitals)
- Condition (diagnoses)
- MedicationStatement (medications)
- Procedure (procedures)
- Encounter (visits)
- DiagnosticReport (reports)
- Immunization (vaccines)

### Future Enhancements:
- Scheduled exports
- Email delivery of exports
- Data visualization
- Comparison across time periods
- Integration with other health apps

---

## Getting Started

1. Start with **Step 1** - Project Setup
2. Complete each step before moving to the next
3. Test thoroughly after each step
4. Document any issues or learnings
5. Adjust plan as needed based on Epic API specifics

Good luck with your project! 🚀

