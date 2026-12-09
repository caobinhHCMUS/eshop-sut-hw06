"""Python-style pseudocode for the HW06 API test-generator Agent Skill.

This is a design reference, not an executable test generator. It shows the
review gates, traceability, and output boundaries expected from the skill.
"""


def build_hw06_test_artifacts(spec_path, approved_endpoints, output_root):
    specification = read_api_specification(spec_path)
    artifacts = []

    for endpoint in approved_endpoints:
        contract = extract_documented_contract(specification, endpoint)
        unknowns = identify_undocumented_rules(contract)
        scenarios = []

        for technique in choose_techniques(endpoint):
            scenarios.extend(
                design_scenarios(
                    endpoint=endpoint,
                    contract=contract,
                    technique=technique,
                    include_security_probes=True,
                )
            )

        test_cases = []
        for index, scenario in enumerate(scenarios, start=1):
            case = make_traceable_case(endpoint, index, scenario)
            case.preconditions = define_setup_steps(scenario, contract)
            case.audit_status, case.audit_reason = audit_against_spec(
                case=case,
                contract=contract,
                unknowns=unknowns,
            )
            test_cases.append(case)

        review_for_speculation(test_cases)
        review_for_safe_test_scope(test_cases, approved_endpoints)
        artifacts.extend(
            write_markdown_and_postman_files(
                test_cases=test_cases,
                output_root=output_root,
                allowed_root="HW6",
            )
        )

    append_ai_audit_entry(
        path="HW6/docs/AI_Audit_Report.md",
        step="Generate / Audit",
        outputs=artifacts,
    )
    return artifacts


def execute_when_authorized(collection, environment, test_data):
    require_explicit_execution_approval()
    verify_environment_is_authorized(environment)
    result = run_newman(collection, environment, test_data)
    save_reports(result, output_root="HW6/reports")
    record_measured_counts(result)
    append_ai_audit_entry(
        path="HW6/docs/AI_Audit_Report.md",
        step="Execute",
        outputs=result.report_paths,
    )
    return result
