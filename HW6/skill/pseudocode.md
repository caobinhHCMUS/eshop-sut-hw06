# Agent Skill Pseudocode — G9.5

```text
INPUT approved feature scope, API specification, and SUT observations
CONFIRM scope and constraints before generating test cases
FOR each approved endpoint
    extract method, path, auth, headers, parameters, body, validation, and responses
    compare expected behavior with the approved requirements
    draft positive, negative, boundary, authorization, and security scenarios
    map each scenario to a traceable test case identifier
    review that no request targets or modifies anything outside the local SUT
    write deliverables only under HW6/docs or HW6/postman
    append the interaction summary to HW6/docs/AI_Audit_Report.md
    create a dedicated commit containing only the HW6 deliverables
END FOR
IF execution is explicitly requested
    run the approved Postman collection with Newman
    save HTML and tabular outputs under HW6/reports
    record execution results and update the audit log
    create a dedicated commit containing only the resulting HW6 artifacts
END IF
```
