# Epic FHIR API Research

## Overview
This document tracks research findings about Epic's FHIR API.

## API Documentation Links
- [Epic FHIR API Documentation](https://fhir.epic.com/)
- [Epic Developer Portal](https://fhir.epic.com/Developer/Index)
- [FHIR R4 Specification](https://www.hl7.org/fhir/R4/)

## Authentication

### OAuth2 Flow
- **Type**: Authorization Code Flow
- **Required Scopes**: TBD (to be filled after research)
- **Token Endpoint**: TBD
- **Authorization Endpoint**: TBD

### Notes
- 

## Available FHIR Resources

### Common Resources to Test
- [ ] Patient
- [ ] Observation (Lab results, vitals)
- [ ] Condition (Diagnoses)
- [ ] MedicationStatement (Medications)
- [ ] Procedure
- [ ] Encounter (Visits)
- [ ] DiagnosticReport
- [ ] Immunization

## API Endpoints

### Base URL
- **Sandbox**: TBD
- **Production**: TBD

### Endpoint Patterns
- `GET /Patient/{id}` - Get patient info
- `GET /Observation?patient={id}` - Get observations
- `GET /Condition?patient={id}` - Get conditions

## Rate Limits
- TBD

## Pagination
- FHIR uses Bundle resources with `next` links
- Need to implement pagination handling

## Testing
- Epic provides sandbox environment
- Sandbox URL: TBD

## Questions to Answer
1. What are the exact OAuth2 endpoints for my Epic instance?
2. What scopes are required/available?
3. Are there any special headers required?
4. What's the rate limit?
5. How do I get sandbox access?

## Findings
- 

