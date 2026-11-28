# {{PROJECT_NAME}} — Project Definition

> Fill this in once when the project starts. It describes the project itself, not the current task. Keep it concise and update it when the project's purpose, constraints, or architecture materially changes.

## 1. Purpose

- **What this project does:** {{ONE_OR_TWO_SENTENCES}}
- **Who it is for:** {{INTENDED_USERS}}
- **Primary outcomes:** {{WHAT_SUCCESS_LOOKS_LIKE}}

## 2. Scope and boundaries

- **In scope:** {{WHAT_THIS_PROJECT_DOES}}
- **Out of scope:** {{WHAT_THIS_PROJECT_DOES_NOT_DO}}
- **Non-negotiable constraints:** {{PLATFORM_PRIVACY_SECURITY_COST_PERFORMANCE_OR_OTHER_LIMITS}}

## 3. Technology and runtime

- **Languages / frameworks:** {{LANGUAGES_AND_FRAMEWORKS}}
- **Supported platforms:** {{PLATFORMS_AND_VERSIONS}}
- **External services / models:** {{NONE_OR_LIST_WITH_PURPOSE_AND_REQUIREMENTS}}
- **Configuration and secrets:** {{WHERE_CONFIGURATION_LIVES; NEVER PUT_SECRET_VALUES_HERE}}

## 4. Architecture overview

{{SHORT_DESCRIPTION_OF_MAJOR_COMPONENTS_AND_HOW_DATA_FLOWS}}

## 5. Important paths

| Path | Responsibility |
|---|---|
| `{{PATH}}` | {{PURPOSE}} |

## 6. Data and compatibility

- **Persistent data / formats:** {{FILES_DATABASES_SNAPSHOTS_OR_NONE}}
- **Compatibility requirements:** {{SUPPORTED_FORMATS_VERSIONS_OR_NONE}}
- **Safe failure / recovery behavior:** {{WHAT_HAPPENS_ON_INVALID_INPUT_OR_FAILURE}}

## 7. Development commands

```text
Install: {{COMMAND_OR_NOT_REQUIRED}}
Run:     {{COMMAND}}
Test:    {{COMMAND}}
Check:   {{LINT_TYPECHECK_OR_OTHER_COMMAND}}
Build:   {{COMMAND_OR_NOT_REQUIRED}}
```

## 8. Quality and safety requirements

- **Tests required for changes:** {{PROJECT_SPECIFIC_TEST_EXPECTATIONS}}
- **Security / privacy considerations:** {{PROJECT_SPECIFIC_RISKS_AND_RULES}}
- **Performance / resource bounds:** {{MEASURED_OR_REQUIRED_LIMITS; DO_NOT_GUESS}}
- **Accessibility / usability:** {{REQUIREMENTS_OR_NOT_APPLICABLE}}

## 9. Decisions and terminology

- {{IMPORTANT_DECISION_OR_TERM}} — {{MEANING_AND_REASON}}

## 10. Ownership and review

- **Project owner / approver:** {{PERSON_OR_ROLE}}
- **Changes requiring explicit approval:** {{RELEASES_DATA_MIGRATIONS_SECURITY_OR_OTHER}}

---

**Maintenance rule:** keep this as the stable project reference. Put changing work, progress, and next steps in `plan.md`.
