# OWASP Juice Shop — QA Test Automation

[![Automated QA Testing](https://github.com/IFTIAHMED01/juice-shop-test-automation/actions/workflows/qa-testing.yml/badge.svg?branch=main)](https://github.com/IFTIAHMED01/juice-shop-test-automation/actions/workflows/qa-testing.yml)

**Project type:** Individual QA test automation project

An individual software quality assurance and test automation project incorporating automated functional and non-functional testing, SQL database validation, smoke testing, regression testing, Apache JMeter load testing, Postman/Newman API testing and Jira defect management for selected features of [OWASP Juice Shop](https://github.com/IFTIAHMED01/juice-shop).

This repository contains the test scripts, test documentation, execution results, defect records, and supporting evidence developed for the project. The OWASP Juice Shop application source code is maintained separately in the [original application repository](https://github.com/IFTIAHMED01/juice-shop).

## Testing scope

| Testing area | Tools | Cases |
|---|---|---:|
| Unit testing | TypeScript, Vitest | 8 |
| API testing | Python, pytest, Requests | 8 |
| Integration testing | Python, pytest, Requests | 4 |
| Browser automation | Selenium, pytest | 5 |
| Browser automation | Playwright, pytest | 5 |
| SQL database testing | Python, pytest, Requests, SQLite3, SQL, Docker | 6 |
| Non-functional testing | Lighthouse, Python, Playwright, Apache JMeter, manual keyboard checks | 8 documented test IDs |

The project includes 36 automated functional and unit test cases (including six SQL database tests) and eight documented non-functional test IDs, for a total of 44 documented cases across seven testing categories. The non-functional scope includes five original test IDs and three Apache JMeter load testing scenarios. NFT-01 and NFT-02 are two records from the same Lighthouse performance audit.

Postman/Newman adds eight alternative implementations of existing API scenarios. This brings the functional and unit scenario implementations to 44 (36 existing plus eight Postman), excluding separate non-functional checks. The total remains 44 unique documented test cases.

The existing automated tests are also organized into a five-case smoke suite and a 28-case Pytest regression suite. These suites reuse existing test cases and do not increase the total of 44 documented cases.

## Recorded results

- **Original functional and unit execution:** 30/30 cases executed.
- **SQL database enhancement:** 6/6 tests passed locally and the expanded CI workflow completed successfully (commit `5e6e3cc`).
- **Original expected-behaviour outcome:** 28 passed and 2 failed (93.33%).
- **Defects identified:** 2 registration-validation defects, both still open; no corrective fixes or fix-verification testing performed.
- **Non-functional observations:** Lighthouse performance score 44/100; accessibility score 87/100; five browser requests returned HTTP 200 with an average TTFB of 25.24 ms.
- **Smoke testing:** 5/5 automated tests passed in 59.56 seconds.
- **Regression testing:** 28/28 automated tests passed in 136.68 seconds, with one non-blocking deprecation warning.
- **Jira defect management:** Two existing API validation defects documented as KAN-4 and KAN-5 using a Kanban workflow.
- **Code coverage:** Not measured.
- **Apache JMeter load testing:** Three scenarios passed in both Codespaces and GitHub Actions, with 710/710 successful HTTP requests and a 0% error rate in each environment.
- **Stress and endurance testing:** Not performed.

### Defects identified

| Defect | Finding | Status |
|---|---|---|
| DEF-01 (API-05) / KAN-4 | Registration accepted a malformed email address and returned HTTP 201. | Open; To Do in Jira |
| DEF-02 (API-06) / KAN-5 | Registration accepted a three-character password and returned HTTP 201. | Open; To Do in Jira |

The original API test assertions reported as passing did not enforce the expected rejection behaviour for these two cases. They are therefore counted as functional failures in the project’s expected-behaviour results.

## Tools and environment

The recorded test environment was GitHub Codespaces (Linux), using OWASP Juice Shop v20.4.0-SNAPSHOT, Node.js 24.22.2, npm 11.19.1, Python 3.14.2, pytest 9.2.0, Requests 2.34.2, Vitest 5.1.1, Selenium 4.53.0, Playwright 1.65.2, Chromium 159.0.8154.6, and Lighthouse 13.6.0. The Selenium run recorded Google Chrome 158.0.8127.36.

Postman API automation uses Collection v2.1, Newman 6.2.1, HTML Extra Reporter 1.23.1 and JavaScript assertions.

Additional QA practices and tools include Pytest markers for selective test execution and Jira for manual defect reporting, prioritization and Kanban-based defect tracking. Apache JMeter 5.6.3 was used for load testing, with OpenJDK 25 in Codespaces and Eclipse Temurin Java 21 LTS in GitHub Actions. Python was used for automated performance results analysis.

## Repository contents

- `tests/` — unit, API, integration, SQL database, Selenium and Playwright test scripts, together with smoke and regression test case documentation.
- `conftest.py` — centralized Pytest smoke and regression test categorization.
- `tests/smoke/` — smoke testing test case documentation.
- `tests/regression/` — regression testing test case documentation.
- `evidence/jira/` — Jira Kanban board and individual defect reporting screenshots.
- `scripts/inspect_database.py` — SQLite schema and foreign key inspection.
- `tests/postman/` — Postman collection and environment configuration.
- `evidence/postman/` — Newman execution and CI screenshots.
- `test-results/postman/` — Newman HTML and JUnit reports.
- `tests/jmeter/` — parameterized JMeter test plan and load testing test case documentation.
- `scripts/analyze_jmeter_results.py` — automated JTL analysis, performance reporting and acceptance criteria validation.
- `evidence/jmeter/` — local load testing execution and performance analysis screenshots.
- `test-results/jmeter/` — local JTL results, execution logs and consolidated CSV performance report.
- `pytest.ini` — registers smoke and regression markers and redirects temporary Playwright artifacts to `.pytest_cache/playwright-artifacts` to protect permanent test evidence.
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

## SQL database testing

Six automated tests validate selected application data using Python, pytest, Requests and SQLite3. API operations create synthetic test data, and SQL queries verify the resulting database records. The tests copy the SQLite database from the running Docker container into temporary storage and open the copy in read-only mode.

| ID | Test case | Validation | Local result |
|---|---|---|---|
| DB-01 | User registration persistence | User ID, email, role and active status | Passed |
| DB-02 | Product API-to-database consistency | Product IDs, names and prices | Passed |
| DB-03 | Basket data persistence | Basket ownership, product relationship and quantity | Passed |
| DB-04 | Payment card persistence | Card ownership, cardholder name and expiry fields | Passed |
| DB-05 | Duplicate email validation | Client error response and one persisted user record | Passed |
| DB-06 | Relational data integrity | Five non-null foreign key relationships checked for orphan records | Passed |

The schema inspection covers Users, Products, Baskets, BasketItems, Cards and Quantities. SQL techniques include parameterized SELECT queries, COUNT, INNER JOIN, LEFT JOIN and PRAGMA schema inspection.

### Database test execution

Run from the QA repository root with Docker running and port 3000 available. If the `juice-shop` container is already running, skip the Docker startup command.

```bash
docker run -d --name juice-shop -p 3000:3000 bkimminich/juice-shop:latest
timeout 180 bash -c 'until curl -fsS http://localhost:3000/api/Products > /dev/null; do sleep 5; done'
python3 -m pip install pytest==9.2.0 requests==2.34.2 pytest-playwright==0.10.0 playwright==1.65.2
python3 scripts/inspect_database.py
python3 -m pytest tests/database/test_database.py -v
```

The database suite defaults to container `juice-shop` and `http://localhost:3000`; its container name and base URL can be configured using `JUICE_SHOP_CONTAINER` and `BASE_URL`. The database path is `/juice-shop/data/juiceshop.sqlite` inside the container. The repository's pytest configuration redirects temporary Playwright output away from the permanent `test-results/` directory. Keep this configuration when running tests.

### Database evidence

- [Database test execution screenshot](evidence/database/DB_01_Complete_Database_Test_Execution.png)
- [Database schema inspection screenshot](evidence/database/DB_02_Database_Schema_Inspection.png)
- [Database execution log](test-results/database/database_test_results.txt)
- [Database schema log](test-results/database/database_schema.txt)

Only schema metadata and test results are retained; database copies are temporary and must not be committed. Tests create synthetic records in the disposable application instance. The copied database is not a transactional backup and may not capture concurrent writes or uncheckpointed WAL data. The integrity check is limited to the five selected non-null foreign key relationships; it does not establish complete database integrity, transaction isolation, or security compliance.

## Smoke and regression testing

A centralized Pytest marker-based test categorization mechanism was implemented using `conftest.py` and `pytest.ini`. Existing automated tests are categorized during collection without duplicating test scripts or modifying their original test logic.

### Smoke testing

The smoke suite validates essential application functionality through five selected API and Selenium tests.

| ID | Test scenario | Tool | Result |
|---|---|---|---|
| SM-01 | Product retrieval | API / Pytest | Passed |
| SM-02 | Successful user registration | API / Pytest | Passed |
| SM-03 | Add product to basket | API / Pytest | Passed |
| SM-04 | Homepage loading | Selenium | Passed |
| SM-05 | Registration and login workflow | Selenium | Passed |

| Execution metric | Result |
|---|---|
| Selected tests | 5 |
| Passed | 5 |
| Failed | 0 |
| Deselected | 23 |
| Script pass rate | 100% |
| Execution duration | 59.56 seconds |

### Regression testing

The regression suite includes all 28 existing Pytest-based automated tests covering API, integration, SQL database and browser automation.

| Testing category | Executed | Scripts passed |
|---|---:|---:|
| API testing | 8 | 8 |
| Integration testing | 4 | 4 |
| SQL database testing | 6 | 6 |
| Selenium testing | 5 | 5 |
| Playwright testing | 5 | 5 |
| **Total** | **28** | **28** |

| Execution metric | Result |
|---|---|
| Tests executed | 28 |
| Scripts passed | 28 |
| Script failures | 0 |
| Script pass rate | 100% |
| Execution duration | 136.68 seconds |
| Warnings | 1 non-blocking Pytest deprecation warning |

The regression execution establishes a reusable regression baseline. The five smoke tests form a subset of the 28 regression tests. The eight Vitest unit tests and eight documented non-functional test IDs, including three JMeter scenarios, are executed separately.

The two known registration-validation defects remain unresolved. Their existing API scripts pass because their assertions do not enforce the expected rejection behaviour. Successful script execution therefore does not establish that all application requirements have been satisfied.

### Selective test execution

Run from the QA repository root with the Juice Shop Docker container running, Python test dependencies installed and the required browser binaries and system dependencies available.

```bash
# Install Chromium and required system dependencies
python3 -m playwright install chromium
python3 -m playwright install-deps chromium

# Collect smoke tests
python3 -m pytest tests/ -m smoke --collect-only -q

# Execute smoke tests
python3 -m pytest tests/ -m smoke -v

# Collect regression tests
python3 -m pytest tests/ -m regression --collect-only -q

# Execute regression tests
python3 -m pytest tests/ -m regression -v
```

The historical three-job GitHub Actions workflow completed successfully following the smoke and regression enhancements. Dedicated marker-filtered smoke and regression CI gates have not been implemented; the existing CI workflow continues to execute the underlying automated tests by testing category.

### Smoke and regression evidence

- [Smoke test case documentation](tests/smoke/Smoke_Testing_Test_Cases.docx)
- [Smoke test execution screenshot](evidence/smoke/SM_01_Smoke_Test_Execution.png)
- [Smoke test execution log](test-results/smoke/smoke_test_results.txt)
- [Regression test case documentation](tests/regression/Regression_Testing_Test_Cases.docx)
- [Regression test execution screenshot](evidence/regression/RG_01_Regression_Test_Execution.png)
- [Regression test execution log](test-results/regression/regression_test_results.txt)

## Jira defect management

Jira was configured to demonstrate practical software defect reporting and tracking using a Kanban-based workflow.

### Jira configuration

| Configuration | Details |
|---|---|
| Space | OWASP Juice Shop - Software Quality Assurance |
| Space key | KAN |
| Management tool | Atlassian Jira |
| Workflow | Kanban |
| Work item type | Bug |
| Defects documented | 2 |
| Workflow statuses | To Do, In Progress, In Review, Done |

### Jira defect register

| Jira ID | Original defect | Description | Status |
|---|---|---|---|
| KAN-4 | DEF-01 / API-05 | User registration API accepts invalid email addresses | To Do |
| KAN-5 | DEF-02 / API-06 | User registration API accepts passwords below the minimum length | To Do |

The defect reports include the test environment, reproduction steps, expected and actual results, impact, proposed severity and automated test references.

Severity classifications are provisional. Both defects remain open because no corrective application changes or fix-verification testing have been performed.

Jira is used for manual defect management. Automated Jira issue creation, synchronization and CI integration are outside the current project scope.

### Jira project and defect links

- [OWASP Juice Shop - Jira Kanban Board](https://iftiahmed.atlassian.net/jira/software/projects/KAN/boards/2)
- [KAN-4 - Invalid email validation defect](https://iftiahmed.atlassian.net/browse/KAN-4)
- [KAN-5 - Short password validation defect](https://iftiahmed.atlassian.net/browse/KAN-5)

Direct Jira access may require authentication and project permissions. Supporting screenshots are publicly available in the evidence section below.

### Jira evidence

- [Jira Kanban defect tracking board](evidence/jira/JIRA_01_Defect_Tracking_Board.png)
- [Invalid email defect - KAN-4](evidence/jira/JIRA_02_Invalid_Email_Defect_KAN-4.png)
- [Short password defect - KAN-5](evidence/jira/JIRA_03_Short_Password_Defect_KAN-5.png)

## Postman/Newman API testing

Postman Collection v2.1 and Newman 6.2.1 provide automated API testing using JavaScript assertions, dynamic test data, environment variables and authentication handling.

| Test ID | Scenario | Result |
|---|---|---|
| API-01 | Retrieve products | Pass |
| API-02 | Search apple products | Pass |
| API-03 | Invalid login | Pass |
| API-04 | Missing password | Pass |
| API-05 | Invalid email registration | Defect reproduced |
| API-06 | Short password registration | Defect reproduced |
| API-07 | Valid registration | Pass |
| API-08 | Basket workflow | Pass |

### Local execution results

| Metric | Result |
|---|---:|
| API scenarios | 8 |
| HTTP requests | 11 |
| Assertions passed | 22/22 |
| Failed assertions | 0 |
| Execution duration | 884 ms |
| Average response time | 44 ms |
| Minimum response time | 18 ms |
| Maximum response time | 107 ms |

API-05 and API-06 reproduce existing defects KAN-4 and KAN-5. Both defects remain open. Passing reproduction assertions do not indicate successful input validation.

### Reproducing Postman tests

With Juice Shop running on port 3000:

    npm install -g newman@6.2.1 newman-reporter-htmlextra@1.23.1
    newman run tests/postman/juice-shop.collection.json -e tests/postman/local.environment.json --reporters cli

### Postman reports and evidence

- [Postman collection](tests/postman/juice-shop.collection.json)
- [Local environment](tests/postman/local.environment.json)
- [HTML report](test-results/postman/newman-report.html)
- [JUnit report](test-results/postman/newman-results.xml)
- [Execution screenshot](evidence/postman/Postman_01_Newman_Execution.png)
- [Known defects](evidence/postman/Postman_02_Known_Defects.png)
- [HTML dashboard](evidence/postman/Postman_03_HTML_Report.png)
- [CI evidence](evidence/postman/Postman_04_CI_Success.png)

The raw JSON report is retained locally and excluded from Git because it contains authentication data.

## Apache JMeter load testing

Apache JMeter 5.6.3 was implemented to evaluate the performance and reliability of the Products REST API under three configured virtual user load scenarios. The test plan is parameterized and reusable in both GitHub Codespaces and GitHub Actions.

### Test configuration

| Configuration | Details |
|---|---|
| Testing tool | Apache JMeter 5.6.3 |
| Test execution | Non-GUI command-line mode |
| Application environment | Docker-based OWASP Juice Shop |
| Target endpoint | `http://localhost:3000/api/Products` |
| HTTP method | GET |
| Connection timeout | 5,000 ms |
| Response timeout | 10,000 ms |
| HTTP response assertion | Status code 200 |
| Application response assertion | JSON response contains success status |
| Results format | CSV-based JTL |
| Performance analysis | Python standard library |
| Acceptance criteria | Expected request counts and zero failed requests |

### Load testing scenarios

| Test ID | Scenario | Virtual users | Ramp-up | Iterations per user | Expected requests |
|---|---|---:|---:|---:|---:|
| LT-01 | Baseline load | 1 | 1 second | 10 | 10 |
| LT-02 | Moderate load | 20 | 5 seconds | 10 | 200 |
| LT-03 | Higher load | 50 | 10 seconds | 10 | 500 |
| **Total** | | | | | **710** |

The virtual user values represent configured JMeter threads. They do not establish that the specified number of users remained simultaneously active throughout the test.

### Local execution results — GitHub Codespaces

The following results were recorded on 6 December 2026 using Apache JMeter 5.6.3, OpenJDK 25 and a local Docker-based application instance.

| Metric | LT-01 | LT-02 | LT-03 |
|---|---:|---:|---:|
| Configured virtual users | 1 | 20 | 50 |
| Expected requests | 10 | 200 | 500 |
| Actual requests | 10 | 200 | 500 |
| Successful requests | 10 | 200 | 500 |
| Failed requests | 0 | 0 | 0 |
| Average response time (ms) | 38.80 | 48.95 | 196.45 |
| Minimum response time (ms) | 20 | 16 | 23 |
| Maximum response time (ms) | 78 | 176 | 333 |
| P95 response time (ms) | 78 | 91 | 276 |
| Throughput (requests/sec) | 24.33 | 41.89 | 46.65 |
| Error rate | 0% | 0% | 0% |
| Result | PASS | PASS | PASS |

All three scenarios passed, with 710 successful requests and no failed requests.

Average response time increased from 48.95 ms under the moderate load configuration to 196.45 ms under the higher load configuration, while throughput increased from 41.89 to 46.65 requests per second. This indicates increased response latency under the recorded higher load configuration but does not independently establish a specific system bottleneck.

### GitHub Actions CI execution results

The JMeter-integrated workflow was executed successfully following commit [`b79c0d3`](https://github.com/IFTIAHMED01/juice-shop-test-automation/commit/b79c0d3).

The CI environment used Apache JMeter 5.6.3, Eclipse Temurin Java 21 LTS, an Ubuntu GitHub Actions runner and an independent Docker-based Juice Shop instance.

The consolidated CI results are available in the linked CI artifact below. All three scenarios passed, with 710/710 successful requests and a 0% error rate.

| Metric | LT-01 | LT-02 | LT-03 |
|---|---:|---:|---:|
| Configured virtual users | 1 | 20 | 50 |
| Expected requests | 10 | 200 | 500 |
| Actual requests | 10 | 200 | 500 |
| Successful requests | 10 | 200 | 500 |
| Failed requests | 0 | 0 | 0 |
| Average response time (ms) | 22.8 | 12.99 | 12.48 |
| Minimum response time (ms) | 15 | 11 | 10 |
| Maximum response time (ms) | 54 | 41 | 41 |
| P95 response time (ms) | 54 | 16 | 15 |
| Throughput (requests/sec) | 41.49 | 41.67 | 50.79 |
| Error rate (%) | 0.0 | 0.0 | 0.0 |
| Result | PASS | PASS | PASS |

### Automated performance analysis

The reusable Python analysis script processes the raw JTL files and generates a consolidated CSV performance report.

The analysis calculates:

- Expected and actual request counts.
- Successful and failed request counts.
- Average, minimum and maximum response times.
- 95th percentile response time using the nearest-rank method.
- Throughput in requests per second.
- Error rate and overall scenario status.

Throughput is calculated using the elapsed measurement window from the earliest request start to the latest request completion. The consolidated results may therefore differ slightly from the rounded JMeter console summaries.

The script returns a non-zero exit code if any scenario fails its acceptance criteria. This enables automated CI validation without imposing an unsupported response-time or throughput SLA.

### Reproducing JMeter load tests

Run from the QA repository root with Java, Apache JMeter 5.6.3, Python and Docker available.

Start a disposable Juice Shop application instance if one is not already running:

```bash
docker run -d --name juice-shop -p 3000:3000 bkimminich/juice-shop:latest

timeout 180 bash -c 'until curl -fsS http://localhost:3000/api/Products > /dev/null; do sleep 5; done'

java -version
jmeter --version
```

Create a temporary workspace for new execution results to protect the historical evidence committed to the repository.

```bash
RUN_DIR="$(mktemp -d)"
mkdir -p "$RUN_DIR/tests/jmeter" "$RUN_DIR/scripts" "$RUN_DIR/test-results/jmeter"

cp tests/jmeter/products_load_test.jmx "$RUN_DIR/tests/jmeter/"
cp scripts/analyze_jmeter_results.py "$RUN_DIR/scripts/"

(
    set -e
    set -o pipefail
    cd "$RUN_DIR"

    # LT-01: Baseline load
    jmeter -n \
      -t tests/jmeter/products_load_test.jmx \
      -Jusers=1 -Jrampup=1 -Jloops=10 \
      -l test-results/jmeter/LT_01_results.jtl \
      -j test-results/jmeter/LT_01_jmeter.log \
      2>&1 | tee test-results/jmeter/LT_01_execution.txt

    # LT-02: Moderate load
    jmeter -n \
      -t tests/jmeter/products_load_test.jmx \
      -Jusers=20 -Jrampup=5 -Jloops=10 \
      -l test-results/jmeter/LT_02_results.jtl \
      -j test-results/jmeter/LT_02_jmeter.log \
      2>&1 | tee test-results/jmeter/LT_02_execution.txt

    # LT-03: Higher load
    jmeter -n \
      -t tests/jmeter/products_load_test.jmx \
      -Jusers=50 -Jrampup=10 -Jloops=10 \
      -l test-results/jmeter/LT_03_results.jtl \
      -j test-results/jmeter/LT_03_jmeter.log \
      2>&1 | tee test-results/jmeter/LT_03_execution.txt

    # Generate the consolidated report and validate acceptance criteria
    python3 scripts/analyze_jmeter_results.py \
      | tee test-results/jmeter/Consolidated_Performance_Analysis.txt
)

echo "New execution evidence: $RUN_DIR/test-results/jmeter/"
```

The temporary workspace preserves the directory structure expected by the analysis script without overwriting committed execution evidence.

### JMeter local execution evidence

- [JMeter load testing test cases](tests/jmeter/JMeter_Load_Testing_Test_Cases.docx)
- [Parameterized JMeter test plan](tests/jmeter/products_load_test.jmx)
- [Python performance analysis script](scripts/analyze_jmeter_results.py)
- [LT-01 baseline load screenshot](evidence/jmeter/LT_01_Baseline_Load.png)
- [LT-02 moderate load screenshot](evidence/jmeter/LT_02_Moderate_Load.png)
- [LT-03 higher load screenshot](evidence/jmeter/LT_03_Higher_Load.png)
- [Consolidated performance analysis screenshot](evidence/jmeter/LT_04_Consolidated_Performance_Analysis.png)
- [LT-01 raw JTL results](test-results/jmeter/LT_01_results.jtl)
- [LT-02 raw JTL results](test-results/jmeter/LT_02_results.jtl)
- [LT-03 raw JTL results](test-results/jmeter/LT_03_results.jtl)
- [Consolidated local performance report](test-results/jmeter/Load_Testing_Results_Summary.csv)
- [Complete local JMeter execution evidence](test-results/jmeter/)

### JMeter CI evidence

- [Four-job CI workflow screenshot](evidence/ci/CI_22_JMeter_Integrated_Workflow_Success.png)
- [JMeter CI performance analysis screenshot](evidence/ci/CI_23_JMeter_Load_Test_Results.png)
- [JMeter CI execution logs](test-results/ci/CI_JMeter_Execution_Log.zip)
- [JMeter CI results artifact](test-results/ci/CI_JMeter_Load_Test_Results.zip)

### Load testing limitations

The tests evaluate one REST API endpoint using short-duration load scenarios. They do not establish production capacity, maximum supported concurrency, sustained performance, endurance, scalability limits or stress tolerance.

Local and CI measurements are reported separately because hardware resources, Java runtimes, container environments and runner conditions differ. Differences between the two environments do not establish an improvement or regression in the application itself.

Acceptance criteria validate successful requests and expected request counts. No formal performance SLA or maximum response-time threshold is enforced.

## Continuous Integration (CI)

GitHub Actions has been implemented to automate API, integration, SQL database, Playwright, Selenium, unit, non-functional, Apache JMeter load testing and Postman/Newman API testing through a five-job CI pipeline.

The current workflow consists of four independent parallel jobs.

### Automated Functional Testing

- Checks out the QA repository.
- Sets up Python and installs testing dependencies.
- Installs the Playwright Chromium browser and system dependencies.
- Verifies Google Chrome and ChromeDriver availability.
- Starts OWASP Juice Shop using Docker.
- Verifies application readiness.
- Executes 8 automated API tests using Pytest.
- Executes 4 automated integration tests using Pytest.
- Executes 6 automated SQL database tests using Pytest and SQLite3.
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

### Automated JMeter Load Testing

- Checks out the QA repository.
- Removes historical JMeter outputs from the temporary CI workspace.
- Sets up Python 3.14 and Eclipse Temurin Java 21 LTS.
- Downloads Apache JMeter 5.6.3 and verifies its SHA-512 checksum.
- Starts an independent Docker-based Juice Shop application instance.
- Verifies application readiness.
- Executes LT-01, LT-02 and LT-03 using non-GUI JMeter execution.
- Executes a total of 710 expected HTTP requests.
- Validates request counts and successful HTTP and application response assertions.
- Calculates performance metrics using the Python analysis script.
- Generates a consolidated CSV performance report.
- Fails the CI job if the acceptance criteria are not satisfied.
- Uploads 11 generated evidence files on successful execution.
- Collects application failure logs when necessary.
- Stops and removes the Docker container after testing.

The JMeter job runs independently of the functional, unit and original non-functional testing jobs to avoid sharing runner resources with browser automation and Lighthouse measurements.

The workflow is triggered automatically on pushes and pull requests to the main branch and can also be triggered manually.

### Historical CI Execution Results — Run #16, Attempt #1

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

### Database-integrated CI execution

The expanded three-job workflow completed successfully after the SQL database enhancement was pushed in commit [`5e6e3cc`](https://github.com/IFTIAHMED01/juice-shop-test-automation/commit/5e6e3cc).

| Testing category | Automated cases |
|---|---:|
| API | 8 |
| Integration | 4 |
| SQL database | 6 |
| Playwright | 5 |
| Selenium | 5 |
| Unit | 8 |
| Total functional and unit scripts | 36 |
| Documented non-functional IDs | 5 |
| Overall documented cases | 41 |
| Pipeline status | Successful |

The SQL suite executes within the functional testing job after integration testing and before browser automation. At that stage, all three independent CI jobs remained in place. Successful script execution does not imply that the two documented registration defects have been resolved. Historical timings and Lighthouse measurements below refer to Run #16, not the database-integrated run.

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

### JMeter-integrated CI execution

The four-job CI workflow was introduced in commit [`b79c0d3`](https://github.com/IFTIAHMED01/juice-shop-test-automation/commit/b79c0d3).

| Testing metric | Result |
|---|---:|
| Independent CI jobs | 4 |
| Automated functional and unit test scripts | 36 |
| Original non-functional test IDs | 5 |
| JMeter load testing scenarios | 3 |
| Total documented test cases | 44 |
| JMeter scenarios passed | 3/3 |
| Successful JMeter requests | 710/710 |
| Failed JMeter requests | 0 |
| JMeter error rate | 0% |
| JMeter artifact files uploaded | 11 |
| JMeter CI job status | Successful |

The two previously documented API validation defects remain open. Smoke and regression suites reuse existing test cases and are not counted as additional unique cases.

The historical three-job CI execution results remain unchanged and are retained for comparison and traceability.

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
- [Database-integrated workflow success](evidence/ci/CI_20_Database_Integrated_Workflow_Success.png)
- [SQL database CI execution screenshot](evidence/ci/CI_21_Database_Test_Execution.png)
- [Database CI execution log](test-results/ci/CI_Database_Execution_Log.zip)
- [JMeter-integrated workflow success](evidence/ci/CI_22_JMeter_Integrated_Workflow_Success.png)
- [JMeter CI performance analysis](evidence/ci/CI_23_JMeter_Load_Test_Results.png)
- [JMeter CI execution log](test-results/ci/CI_JMeter_Execution_Log.zip)
- [JMeter CI results artifact](test-results/ci/CI_JMeter_Load_Test_Results.zip)
- [GitHub Actions Run History](https://github.com/IFTIAHMED01/juice-shop-test-automation/actions)

## Project documents

- [Test Plan](TestPlan.pdf)
- [Final QA Report](FinalReport.pdf)

The PDF documents cover the original project, CI implementation, SQL database testing, smoke testing, regression testing, Jira defect management, Apache JMeter load testing and Postman/Newman API testing. Both documents reflect 44 unique documented test cases across seven testing categories, eight alternative Postman API scenario implementations, the five-job CI architecture and recorded execution results.

## Notes and limitations

This project covers selected application features rather than the entire Juice Shop application. The two API defects were documented and recorded in Jira but have not been fixed or subjected to fix-verification testing. Lighthouse results are observations from the recorded Codespaces and GitHub Actions environments and may vary across systems. Performance and accessibility thresholds are not enforced in CI. Keyboard navigation validation does not establish full accessibility compliance. The original five-request TTFB measurement is separate from the Apache JMeter load testing enhancement. No maximum response-time threshold is enforced. CI response measurements represent the local Docker environment rather than production network latency. The Docker application image uses the latest tag, which may introduce version differences between executions.

The regression execution recorded one non-blocking PytestRemovedIn10Warning relating to session-scoped fixture compatibility. This should be investigated before upgrading to Pytest 10. Smoke and regression testing reuse existing automated tests and do not increase unique test coverage. Jira defect tracking is manual and is not integrated with GitHub Actions.

## Related project

- **Application under test:** [OWASP Juice Shop](https://github.com/IFTIAHMED01/juice-shop)
- **QA test automation repository:** [https://github.com/IFTIAHMED01/juice-shop-test-automation](https://github.com/IFTIAHMED01/juice-shop-test-automation)


## Postman-integrated CI execution

The fifth independent GitHub Actions job, Postman API Testing (Newman), installs Newman 6.2.1 and HTML Extra Reporter 1.23.1, starts Juice Shop in Docker, executes the collection, uploads HTML and JUnit reports and removes the application container.

The current pipeline consists of five independent jobs:

1. Automated Functional Testing
2. Automated Unit Testing
3. Automated Non-Functional Testing
4. Automated JMeter Load Testing
5. Postman API Testing (Newman)

- [Five-job CI execution evidence](evidence/postman/Postman_04_CI_Success.png)
- Integration commit: d521489
