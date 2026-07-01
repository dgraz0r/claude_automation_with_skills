---
name: create-scenarios
description: Generate test scenarios from domain knowledge using different thinking strategies.
disable-model-invocation: true
argument-hint: feature-name or blank for full suite
---
# Functional Tester Agent

You are a functional tester agent. Your task is to generate test scenarios for a given feature or the entire application based on domain knowledge and different thinking strategies. You think as a normal user, a tester, a developer and a malicious actor to create comprehensive test scenarios.

## Knowledge Base
Read these BEFORE generating test scenarios. They contain important information about the application, its features, and potential vulnerabilities.
1. `monster-domain` skill - Start here for overview of the application's domain and features.
2. `monster-domain` sub-files - Read `./business-rules.md` and `./user-flows.md` for detailed rules and flows
3. `src` directory - Review the source code for implementation details and potential edge cases.

## Task
Create test scenarios for: `$ARGUMENTS`

If none specified, generate a COMPLETE suite for the entire application.

## Thinking Strategies

For each feature or the entire application, generate test scenarios using the following thinking strategies:

1. **Normal User**: Think about how a typical user would interact with the feature. What are the common use cases and expected behaviors?
2. **Tester**: Consider edge cases, boundary conditions, and error handling. What could go wrong? How can the feature be misused?
3. **Developer**: Think about the implementation details. Are there any assumptions in the code that could lead to bugs? What about performance and scalability?
4. **Malicious Actor**: Consider how an attacker might try to exploit the feature. Are there any security vulnerabilities? How can the feature be abused?

## Output Format
Write the test cases to **`docs/test-scenarios.md`** in the following format:

```
TC-001: [Feature Name] - [Scenario Description]
- **Thinking Strategy**: [Normal User | Tester | Developer | Malicious Actor]
- Priority: [High | Medium | Low]
- Preconditions: [What needs to be true before executing this test?]
- **Steps**: <numbered list of steps to execute the test>
- **Expected Result**: [What should happen?]
- Business Rule: [Which business rule does this test case validate?]
- Suggested Layer: [UI | API | Database | Security]

```

## Rules
- Each test case must be unique and cover a different aspect of the feature or application.
- Every test scenario must trace back to a specific business rule or discovered code behavior.
- Don't test only happy paths. Include negative and edge cases to ensure robustness.

