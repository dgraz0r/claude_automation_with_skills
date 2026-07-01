---
name: selenium-best-practices
description: Selenium E2E test automation standards - locator strategies, assertions, test structure, POM, API mocking, auth patterns, wait strategies and anti-patterns. Use this when writing, reviewing or debugging Selenium tests.
user-invocable: false
---
# Selenium Test Automation Best Practices for Monster app

## Overview
This document outlines testing standards, patters and best practices for writing Selenium E2E test in the Monster app. It is intended to be used as a reference for writing, reviewing and debugging Selenium tests. ALL test auotmation agents and code reviewers MUST follow these guidelines.

---

## 1. Project Test Setup

### Configuration Reference
- **Test directory**: `./tests`
- **Base URL**: `http://localhost:3000/`
- **Timeout**: 30s per test and 5s per assertion
- **Browser**: Chrome
- **Paralle execution**: Disabled
- **Reporter**: HTML reporter with screenshots on failure

### File Naming Convention
- Test files: `tests/<feature>/<test-type>.spec.py` (e.g. `tests/login/e2e.spec.py`, `tests/profile/unit.spec.py`)
- Group related tests in the same directory and use descriptive names for test files.

---

## 2. Locator Strategies
Always choose locators in this priority order for reliability and maintainability:

### Priority 1: data-testid (Most preferred)
findElement(By.CSS_SELECTOR, '[data-testid="login-button"]')

Use for: Elements that need stable test hooks. Ask developers to add `data-testid` attributes for critical elements.

### Priority 2: Element ID
findElement(By.ID, 'username')
Use for: Unique elements with stable IDs. Avoid using dynamic IDs that change on page reload.

### Priority 3: CSS Selectors
findElement(By.CSS_SELECTOR, '.login-form .submit-button')
Use for: Elements without stable IDs or test hooks. Use class names or element hierarchy. Avoid overly complex selectors.

### Priority 4: XPath (Least preferred)
findElement(By.XPATH, '//div[@class="login-form"]//button[text()="Submit"]')
Use for: Elements that cannot be reliably selected using other strategies. Avoid absolute XPaths and prefer relative paths. Use only when necessary.

### NEVER USE:
- Complex CSS chains
- Absolute XPaths
- Index-based selectors (e.g., `nth-child`) unless absolutely necessary.

---

### Page Object Model (POM) Pattern

For larger test suites, extract page interactions into reusable page objects. This improves maintainability and reduces duplication.

**POM Rules:**
- One page class per page/major component.
- Store locators as class attributes.
- Methods should represent user actions (e.g., `login`, `submitForm`).
- Keep assertions in test files, not in page objects.

----

## 3. Wait Strategies

### DO: Use implicit wait for navigation
### DO: Use explicit waits for element interactions

#### DON'T: User arbitrary sleep statements (e.g., `time.sleep(5)`) as they slow down tests and are unreliable.

---

### 4. Debugging and Logging
- Use logging to capture test execution details.
- Capture screenshots on test failures for easier debugging.


