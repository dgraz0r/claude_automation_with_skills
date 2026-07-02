# CLAUDE CODE - QA AUTOMATION WITH SKILLS

This little project is a test of what can Claude Code can achieve with simple SKILLS and .md files to guide it through the 
analysis, creation and coding of a test framework for a simple "Monster creation app".

Claude was given access to the code to analyze it first. Along with that, more context was given throug the use of SKILLS files.
These skills basically explain how the app was coded the tech stack, architecture, database structure, business rules and test rules.
We have the following files:
  - monster-domain SKILL.md - Gives an overview of the project, tech stack, architecture and general knowledge
  - Business-rules.md - Provides simple rules/directions by under which the app was developed and that MUST be met. This includes User Journey, Actions allowed/not allowed, etc
  - ui-selectors.md - Provides the UI selectors to be used for testing for the most important elements on the page
  - user-flows.md - Gives insight of how the user will interact with the application and test data
  - test-strategy.md - Gives the agent context on how to analyze test scenarios and assign optimal test pyramid layers (Unit, API, Component, E2E)
  - create-scenarios.md - Generates test scenarios from domain knowledge using different thinking strategies.
  - generate-tests.md - Write Selenium E2E tests with real browser valiation and self-healing debug loop.
  - selenium-best-practices - Selenium E2E test automation standards - locator strategies, assertions, test structure, POM, API mocking, auth patterns, wait strategies and anti-patterns. 

All these files provide an ample context to the LLM so it can more accurately produce quality test cases and analysis. However, not all is perfect...
Here is a list of the problems encountered during this project:
  - In the first run the LLM has trouble loading the skill files. Solution ---> Whole project needed to be reloaded
  - First run took some time to complete because it needed to read all the context files.
  - Even though the app contained bugs the LLM adapted the test scenarios to give a "success" result instead of giving a "failed" and raise a flag.
  - LLM first ignored the requirement to capture a log of all the steps performed during the test automation.
    
Most of these bugs were solved asking Claude to perform the specific step that was missing except for the modification of test scenarios to make it a "success". Even though instructions were given to
make the test scenario according to the business rules and not to give a "success" message, the LLM continue givin the same result and even suggesting to modify the source code of the app to avoid having a "failed" test.
This is a thing still being worked on.
