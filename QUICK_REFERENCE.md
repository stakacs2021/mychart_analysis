# Quick Reference Guide

## Epic FHIR API Quick Links

### Documentation
- **Epic FHIR API Docs**: https://fhir.epic.com/
- **Epic Developer Portal**: https://fhir.epic.com/Developer/Index
- **FHIR R4 Specification**: https://www.hl7.org/fhir/R4/

### Authentication
- **OAuth2 Flow**: Authorization Code flow
- **Required Scopes**: 
  - `patient/*.read` - Read patient data
  - `user/*.read` - Read user data
- **Token Endpoint**: Varies by Epic instance (e.g., `https://fhir.epic.com/interconnect-fhir-oauth/oauth2/token`)

### Common FHIR Endpoints
```
GET /Patient/{id}                    # Patient demographics
GET /Observation?patient={id}        # Lab results, vitals
GET /Condition?patient={id}          # Diagnoses
GET /MedicationStatement?patient={id} # Medications
GET /Procedure?patient={id}          # Procedures
GET /Encounter?patient={id}          # Visits
GET /DiagnosticReport?patient={id}   # Reports
GET /Immunization?patient={id}       # Vaccines
```

### Important Notes
- **Base URL**: Varies by Epic instance (e.g., `https://fhir.epic.com/interconnect-fhir-oauth/api/FHIR/R4`)
- **Pagination**: Use `Bundle.next` links to get all results
- **Rate Limits**: Check Epic documentation for your instance
- **Sandbox**: Epic provides sandbox for testing

## Common FHIR Resource Fields

### Patient
- `id`, `name`, `birthDate`, `gender`, `address`, `telecom`

### Observation (Lab Results)
- `code` (what was measured)
- `valueQuantity` (the result)
- `effectiveDateTime` (when)
- `status`

### Condition (Diagnoses)
- `code` (diagnosis)
- `onsetDateTime`
- `severity`

### MedicationStatement
- `medicationCodeableConcept` (medication name)
- `dosage` (how to take)
- `effectivePeriod` (when prescribed)

## Development Tips

1. **Start with Sandbox**: Use Epic's sandbox before production
2. **Test Incrementally**: Test each endpoint separately
3. **Handle Errors**: FHIR returns OperationOutcome for errors
4. **Respect Rate Limits**: Implement throttling if needed
5. **Log Everything**: Keep logs for debugging (but not PHI!)

## Example API Call Structure

```javascript
// Example: Get patient info
const response = await fetch(
  `${baseUrl}/Patient/${patientId}`,
  {
    headers: {
      'Authorization': `Bearer ${accessToken}`,
      'Accept': 'application/fhir+json'
    }
  }
);
const patient = await response.json();
```

## CSV Export Considerations

When converting FHIR to CSV:
- Flatten nested structures (e.g., `name[0].given[0]` → `first_name`)
- Handle arrays (create multiple rows or comma-separated values)
- Include resource type column
- Handle missing/null values
- Escape special characters properly

