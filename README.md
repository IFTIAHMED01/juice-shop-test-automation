# OWASP Juice Shop — QA Test Automation

[![Automated QA Testing](https://github.com/IFTIAHMED01/juice-shop-test-automation/actions/workflows/qa-testing.yml/badge.svg?branch=main)](https://github.com/IFTIAHMED01/juice-shop-test-automation/actions/workflows/qa-testing.yml)

**Project type:** Individual QA test automation project

An individual software quality assurance and test automation project covering selected functional and non-functional features of [OWASP Juice Shop](https://github.com/IFTIAHMED01/juice-shop).

This repository contains the test scripts, test documentation, execution results, defect records, and supporting evidence developed for the project. The OWASP Juice Shop application source code is maintained separately in the [original application repository](https://github.com/IFTIAHMED01/juice-shop).

## Testing scope

| Testing area | Tools | Cases |
|---|---|---:|
| Unit testing | TypeScript, Vitest | 8 |
| API testing | Python, pytest, Requests | 8 |
| Integration testing | Python, pytest, Requests | 4 |
| Browser automation | Selenium, pytest | 5 |
| Browser automation | Playwright, pytest | 5 |
| Non-functional testing | Lighthouse, Python, Playwright, manual keyboard checks | 5 documented test IDs |

The project includes 30 functional test cases and five documented non-functional test IDs. NFT-01 and NFT-02 are two records from the same Lighthouse performance audit, so the five IDs represent four distinct non-functional checks.

## Recorded results

- **Functional execution:** 30/30 cases executed.
- **Expected-behaviour outcome:** 28 passed and 2 failed (93.33%).
- **Defects identified:** 2 registration-validation defects, both still open and not retested.
- **Non-functional observations:** Lighthouse performance score 44/100; accessibility score 87/100; five browser requests returned HTTP 200 with an average TTFB of 25.24 ms.
- **Code coverage:** Not measured.
- **Load/stress testing:** Not performed. The response-time check used five sequential requests only.

### Defects identified

| Defect | Finding | Status |
|---|---|---|
| DEF-01 (API-05) | Registration accepted a malformed email address and returned HTTP 201. | Open; not retested |
| DEF-02 (API-06) | Registration accepted a three-character password and returned HTTP 201. | Open; not retested |

The original API test assertions reported as passing did not enforce the expected rejection behaviour for these two cases. They are therefore counted as functional failures in the project’s expected-behaviour results.

## Tools and environment

The recorded test environment was GitHub Codespaces (Linux), using OWASP Juice Shop v20.4.0-SNAPSHOT, Node.js 24.22.2, npm 11.19.1, Python 3.14.2, pytest 9.2.0, Requests 2.34.2, Vitest 5.1.1, Selenium 4.53.0, Playwright 1.65.2, Chromium 159.0.8154.6, and Lighthouse 13.6.0. The Selenium run recorded Google Chrome 158.0.8127.36.

## Repository contents

- `tests/` — unit, API, integration, Selenium, and Playwright test scripts.
- `non_functional/` — non-functional test scripts.
- `test-results/` — execution summaries and result records.
- `evidence/` — screenshots, reports, and supporting test evidence.
- `requirements.txt` — Python test dependencies, if included in this repository.
- `TestPlan.pdf` — testing objectives, scope, approach, environment, risks, and limitations.
- `FinalReport.pdf` — consolidated results, defect analysis, recommendations, and appendices.
- `defect-register.xlsx` — defect details and tracking.

## Reproducing the tests

The original tests were executed with the test files located in the OWASP Juice Shop project environment. The unit tests also rely on application source files (including `lib/utils.ts`). Therefore, this standalone QA repository does not contain the full Juice Shop application source.

1. Clone the [OWASP Juice Shop application repository](https://github.com/IFTIAHMED01/juice-shop) and follow its installation instructions.
2. Start the application from its project directory:

   ```bash
   npm install
   npm start
   ```

3. Confirm that the application is available at `http://localhost:3000`.
4. Make the QA test folders available at the corresponding paths in the Juice Shop project directory. Preserve the relative location of `tests/unit/` because the unit tests use the application utility source.
5. Install the Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Install the Playwright browser:

   ```bash
   playwright install chromium
   ```

### Test commands

Run these commands from the Juice Shop project directory after placing the QA test folders there:

```bash
# Unit
npx vitest run tests/unit/utils.unit.test.ts

# API
pytest tests/api/ -v

# Integration
pytest tests/integration/ -v

# Selenium
pytest tests/selenium/test_juice_shop_selenium.py -v

# Playwright
pytest tests/playwright/test_juice_shop_playwright.py -v

# Non-functional checks
python non_functional/nft04_keyboard_test.py
python non_functional/nft04_dropdown_test.py
python non_functional/nft05_server_response_test.py
```

Some checks require browser interaction or a manual Lighthouse audit; see the test plan and result records for their individual procedures. Use test accounts and generated test data only. Do not commit real passwords, tokens, `.env` files, or other secrets.

## Continuous Integration (CI)

GitHub Actions has been implemented to automate API, integration, Playwright, Selenium, unit and non-functional testing through a CI pipeline.

The workflow consists of three independent parallel jobs.

### Automated Functional Testing

- Checks out the QA repository.
- Sets up Python and installs testing dependencies.
- Installs the Playwright Chromium browser and system dependencies.
- Verifies Google Chrome and ChromeDriver availability.
- Starts OWASP Juice Shop using Docker.
- Verifies application readiness.
- Executes 8 automated API tests using Pytest.
- Executes 4 automated integration tests using Pytest.
- Executes 5 automated Playwright tests using Chromium.
- Executes 5 automated Selenium tests using Google Chrome.
- Stops and removes the Docker container after testing.

### Automated Unit Testing

- Checks out the QA repository and OWASP Juice Shop source code.
- Sets up Node.js 24.
- Installs application dependencies.
- Copies the unit test script and Vitest configuration.
- Executes 8 automated unit tests using Vitest.

### Automated Non-Functional Testing

- Checks out the QA repository.
- Sets up Python 3.14 and Node.js 24.
- Installs Playwright, Chromium and Lighthouse 13.6.0.
- Starts OWASP Juice Shop using Docker.
- Verifies application readiness.
- Prepares a directory for newly generated CI evidence.
- Executes Lighthouse performance and accessibility audits (NFT-01, NFT-02 and NFT-03).
- Executes keyboard navigation and dropdown validation using Playwright (NFT-04).
- Executes five server response time measurements and validates HTTP responses (NFT-05).
- Generates HTML, JSON, CSV and screenshot evidence.
- Automatically uploads non-functional testing evidence as a GitHub Actions artifact.
- Stops and removes the Docker container after testing.

The workflow is triggered automatically on pushes and pull requests to the main branch and can also be triggered manually.

### CI Execution Results

| Metric | Result |
|---|---|
| CI Tool | GitHub Actions |
| Workflow Name | Automated QA Testing |
| Environment | Ubuntu |
| Application Setup | Docker |
| Browsers | Chromium and Google Chrome |
| Unit Testing Framework | Vitest 5.1.2 |
| API Tests Executed | 8 |
| API Tests Passed | 8 |
| Integration Tests Executed | 4 |
| Integration Tests Passed | 4 |
| Playwright Tests Executed | 5 |
| Playwright Tests Passed | 5 |
| Selenium Tests Executed | 5 |
| Selenium Tests Passed | 5 |
| Unit Tests Executed | 8 |
| Unit Tests Passed | 8 |
| Total Functional and Unit Tests Executed | 30 |
| Total Functional and Unit Tests Passed | 30 |
| Functional and Unit Test Script Pass Rate | 100% |
| Non-Functional Test Cases Executed | 5 |
| Non-Functional Testing Job Status | Successful |
| Functional Testing Job Duration | 3 minutes 6 seconds |
| Unit Testing Job Duration | 48 seconds |
| Non-Functional Testing Job Duration | 1 minute 28 seconds |
| Overall Pipeline Duration | 3 minutes 9 seconds |
| Reference Workflow | Run #16, Attempt #1 |
| Pipeline Status | Successful |

All 30 automated functional and unit test scripts passed through the CI pipeline. All five non-functional test cases were executed successfully, with keyboard and server response validations passing. The two previously documented API validation defects remain open.

Selenium browser configuration was adapted to support both GitHub Codespaces and GitHub Actions. A centralized popup-handling mechanism was implemented to improve browser synchronization and address intermittent dialog overlay failures.

Two consecutive successful executions of the complete three-job CI pipeline were completed in Run #16, Attempts #1 and #2.

Non-blocking deprecation and configuration compatibility warnings were observed during CI execution.

### Non-Functional CI Execution Results

The following results were recorded during Run #16, Attempt #1.

| Metric | Result |
|---|---|
| Lighthouse Version | 13.6.0 |
| Performance Score | 49/100 |
| Accessibility Score | 87/100 |
| First Contentful Paint (FCP) | 0.7 s |
| Largest Contentful Paint (LCP) | 7.4 s |
| Speed Index | 3.7 s |
| Total Blocking Time (TBT) | 1,260 ms |
| Cumulative Layout Shift (CLS) | 0.065 |
| Keyboard Focus Measurements | 20 |
| Keyboard Navigation Validation | Passed |
| Keyboard Dropdown Validation | Passed |
| Initial Dropdown Value | 16 |
| Selected Dropdown Value | 32 |
| Server Response Measurements | 5 |
| Successful HTTP Responses | 5/5 |
| Average TTFB | 3.0 ms |
| Minimum TTFB | 2.1 ms |
| Maximum TTFB | 4.0 ms |
| Server Response Validation | Passed |
| Automatically Uploaded Evidence Files | 8 |

Lighthouse performance and accessibility audits are measurement-based and do not enforce minimum score thresholds. Successful audit execution does not indicate that all performance or accessibility requirements have been satisfied.

### CI Evidence

- [GitHub Actions Workflow](.github/workflows/qa-testing.yml)
- [CI Execution Screenshots](evidence/ci/)
- [CI API Execution Log](test-results/ci/CI_API_Execution_Log.zip)
- [CI Integration Execution Log](test-results/ci/CI_Integration_Execution_Log.zip)
- [CI Playwright Execution Log](test-results/ci/CI_Playwright_Execution_Log.zip)
- [CI Selenium Execution Log](test-results/ci/CI_Selenium_Execution_Log.zip)
- [CI Unit Execution Log](test-results/ci/CI_Unit_Execution_Log.zip)
- [CI Non-Functional Execution Log](test-results/ci/CI_NonFunctional_Execution_Log.zip)
- [CI Non-Functional Test Results](test-results/ci/CI_NonFunctional_Test_Results.zip)
- [Complete Pipeline Stability Evidence](evidence/ci/CI_19_Complete_Pipeline_Stability.png)
- [GitHub Actions Run History](https://github.com/IFTIAHMED01/juice-shop-test-automation/actions)

## Project documents

- [Test Plan](TestPlan.pdf)
- [Final QA Report](FinalReport.pdf)

## Notes and limitations

This project covers selected application features rather than the entire Juice Shop application. The two API defects were documented but not fixed or retested. Lighthouse results are observations from the recorded Codespaces and GitHub Actions environments and may vary across systems. Performance and accessibility thresholds are not enforced in CI. Keyboard navigation validation does not establish full accessibility compliance. The five-request TTFB measurement is not a load or stress test, and no maximum response time threshold is enforced. CI response measurements represent the local Docker environment rather than production network latency. The Docker application image uses the latest tag, which may introduce version differences between executions.

## Related project

- **Application under test:** [OWASP Juice Shop](https://github.com/IFTIAHMED01/juice-shop)
- **QA test automation repository:** [https://github.com/IFTIAHMED01/juice-shop-test-automation](https://github.com/IFTIAHMED01/juice-shop-test-automation)
