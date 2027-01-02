# 🚀 Automation Exercise - Playwright Test Automation Framework

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Sync%20API-45ba4b.svg?logo=playwright&logoColor=white)](https://playwright.dev/python/)
[![Pytest](https://img.shields.io/badge/Pytest-Test%20Runner-0A9EDC.svg?logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![Design Pattern](https://img.shields.io/badge/Architecture-Page%20Object%20Model%20(POM)-orange.svg)](https://playwright.dev/python/docs/pom)
[![Reporting](https://img.shields.io/badge/Reporting-Pytest--HTML-success.svg)](https://pytest-html.readthedocs.io/)

A modern, production-grade End-to-End (E2E) test automation framework written in **Python** using **Playwright** and **Pytest**. This framework is engineered to validate critical user journeys and business workflows on the [Automation Exercise](https://www.automationexercise.com/) e-commerce platform.

---

## 📑 Table of Contents

- [Architectural Highlights](#-architectural-highlights)
- [Framework Structure](#-framework-structure)
- [Prerequisites](#-prerequisites)
- [Installation & Setup](#-installation--setup)
- [Environment Configuration](#-environment-configuration)
- [Running Tests](#-running-tests)
  - [Basic Execution](#basic-execution)
  - [Cross-Browser Testing](#cross-browser-testing)
  - [Multi-Environment Execution](#multi-environment-execution)
  - [Targeted Test Execution](#targeted-test-execution)
- [Test Coverage Matrix](#-test-coverage-matrix)
- [Observability & Reporting](#-observability--reporting)
  - [HTML Test Reports](#html-test-reports)
  - [Failure Screenshots](#failure-screenshots)
  - [Execution Logs](#execution-logs)
- [Extending the Framework](#-extending-the-framework)
  - [Adding a New Page Object](#adding-a-new-page-object)
  - [Adding a New Test Case](#adding-a-new-test-case)
- [Troubleshooting & Best Practices](#-troubleshooting--best-practices)

---

## 🏛 Architectural Highlights

- **Page Object Model (POM)**: Strict separation of locators, page actions, and test assertions. Page classes inherit common actions from `BasePage`.
- **Cross-Browser Compatibility**: Out-of-the-box support for `Chromium`, `Firefox`, and `WebKit` via CLI flags.
- **Multi-Environment Routing**: Dynamic YAML-based environment switching (`qa`, `uat`, `prod`) using `--env <name>`.
- **Hybrid Test Data Management**:
  - **Dynamic Generation**: Randomized, real-world datasets via `Faker` and custom UUID utilities.
  - **Data-Driven Testing (DDT)**: Parametrized YAML datasets (`login_data.yaml`) using `@pytest.mark.parametrize`.
- **Automated Failure Diagnostics**: Custom Pytest hooks automatically capture high-resolution screenshots on test failure and embed them directly into the HTML execution report.
- **Dual-Channel Logging**: Unified logger routing timestamped debug/info messages to both the console stream and `logs/automation.log`.
- **Secure Secret Handling**: Protected application credentials stored in `.env` and accessed via `python-dotenv`.

---

## 📂 Framework Structure

```text
automationpractice/
├── .vscode/                     # IDE workspace configurations
├── config/                      # Environment-specific configuration files
│   ├── prod.yaml                # Production environment endpoints
│   ├── qa.yaml                  # QA / Test environment endpoints
│   └── uat.yaml                 # UAT staging environment endpoints
├── logs/                        # Centralized execution logs
│   └── automation.log           # Timestamped execution log trace
├── pages/                       # Page Object Model layer
│   ├── __init__.py
│   ├── base_page.py             # Base wrapper for Playwright locators, waits & actions
│   ├── home_page.py             # Home page interactions and navigation bar
│   ├── auth_page.py             # Login, signup entry & authentication validations
│   ├── account_information.py   # User registration form & account creation
│   ├── contact_us_page.py       # Contact form, file upload & JS dialog handling
│   ├── cart_page.py             # Cart page and subscription footer interactions
│   └── products_page.py         # Product listing, product details & search catalog
├── reports/                     # Test execution reporting
│   ├── assets/style.css         # Styling for HTML report
│   └── report.html              # Generated Pytest-HTML interactive report
├── screenshots/                 # Captured failure screenshots
├── test_files/                  # Static test assets (e.g. samplefile.txt for file uploads)
├── testdata/                    # Test data generation and data fixtures
│   ├── __init__.py
│   ├── contact_us_data.py       # Dynamic Faker generator for contact messages
│   ├── login_data.yaml          # Data-driven test scenarios for authentication
│   ├── signup_data.py           # Static signup reference template
│   └── user_data.py             # Dynamic Faker generator for full user registrations
├── tests/                       # Pytest test suites
│   ├── __init__.py
│   ├── test_contact_us.py       # Contact form submission and file attachment tests
│   ├── test_cart_page.py        # Cart page test cases
│   ├── test_home_page.py        # Home page subscription validation
│   ├── test_login.py            # Parametrized positive and negative login tests
│   ├── test_products.py         # Catalog browsing, product details & search tests
│   ├── test_signup.py           # End-to-end registration & duplicate email validations
│   └── test_test_cases.py       # Test cases navigation check
├── utils/                       # Core utility helpers
│   ├── __init__.py
│   ├── config.py                # Runtime configuration state holder
│   ├── email_generator.py       # UUID-based unique email generation
│   ├── logger.py                # Logging setup (Console + File Handler)
│   ├── secrets.py               # Environment variable loader (.env)
│   └── yaml_reader.py           # YAML file parsing helper
├── .env                         # Local application credentials (git-ignored)
├── .env.example                 # Environment variables template
├── .gitignore                   # Git exclusion rules
├── conftest.py                  # Pytest fixtures, CLI flags, browser lifecycle & reporting hooks
├── pytest.ini                   # Pytest default options & HTML report configuration
├── README.md                    # Project documentation
└── requirements.txt             # Python project dependencies
```

---

## ⚙️ Prerequisites

1. **Python 3.10+** installed on your system.
2. **Git** for version control.
3. Access to internet for downloading Playwright browser binaries and dependencies.

---

## 🏗 Running the pipeline in Jenkins (Windows)

The repository's `Jenkinsfile` is a Declarative Pipeline for a Windows Jenkins agent. It verifies Python, creates a workspace virtual environment, installs the Python dependencies and Playwright's Chromium browser, runs pytest in headless mode, and archives the HTML report, screenshots, and log.

### 1. Make Python available to the Jenkins service

Jenkins runs builds as its service account, which may have a different `PATH` from the Windows account you use to open a terminal. Install Python 3.10+ on the Jenkins machine and make sure that account can run `python --version`.

If `python` works in your own terminal but not in Jenkins, add the Python installation and its `Scripts` directory to the **system** `PATH`, then restart the Jenkins Windows service. Alternatively, edit `PYTHON` near the top of `Jenkinsfile` to the full path to `python.exe`, for example:

```groovy
PYTHON = 'C:\\Python312\\python.exe'
```

### 2. Save the test account in Jenkins Credentials

The login tests need a registered Automation Exercise test account. In Jenkins, create a **Username with password** credential with ID `automationexercise-test-account`; use the test account email as the username. The pipeline exposes these as `APP_EMAIL` and `APP_PASSWORD` only while pytest runs. Do not put credentials in the `Jenkinsfile` or commit a `.env` file.

### 3. Create a Pipeline job from source control

1. In Jenkins, select **New Item**, enter a job name, choose **Pipeline**, then select **OK**.
2. In the job's **Pipeline** section, set **Definition** to **Pipeline script from SCM**.
3. Choose **Git**, enter `https://github.com/sanvik027/automationpractice.git`, and select the branch containing the `Jenkinsfile` (for example, `*/master`).
4. Set **Script Path** to `Jenkinsfile`, save, then select **Build Now**.

If Jenkins does not recognize `withCredentials`, install/enable the **Credentials Binding** plugin. The agent also needs internet access to install Python packages and Chromium and to reach the test site.

### 4. Read the build result

The stages show which setup step failed. On completion, open **Build Artifacts** to download `reports/report.html`, failure screenshots, or `logs/automation.log`. A failed pytest assertion correctly marks the build as failed while still archiving any files that were created.

---

## 📦 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd automationpractice
```

### 2. Create and Activate Virtual Environment

**On Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**On macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Python Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Install Playwright Browsers
Download the required browser engines (Chromium, Firefox, WebKit):
```bash
playwright install
```

---

## 🔐 Environment Configuration

Create a local `.env` file in the project root by copying the `.env.example` template:

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

Edit `.env` with your test credentials:
```ini
APP_EMAIL=your_registered_email@yopmail.com
APP_PASSWORD=YourPassword123
```

Environment endpoints can be modified under `config/*.yaml`:
- `config/qa.yaml`
- `config/uat.yaml`
- `config/prod.yaml`

---

## 🧪 Running Tests

### Basic Execution
Run all tests using default settings (Chromium browser, QA environment):
```bash
pytest
```

### Cross-Browser Testing
Execute tests against different browser engines using the `--browser` option:

```bash
# Chromium (Default)
pytest --browser chromium

# Mozilla Firefox
pytest --browser firefox

# WebKit (Safari Engine)
pytest --browser webkit
```

### Multi-Environment Execution
Target different environments using the `--env` option:

```bash
# Run against QA (default)
pytest --env qa

# Run against UAT
pytest --env uat

# Run against Production
pytest --env prod
```

### Targeted Test Execution

```bash
# Run a specific test suite
pytest tests/test_login.py

# Run a specific test function
pytest tests/test_products.py -k "test_search_products"

# Run tests with live verbose console output
pytest -v -s

# Run in parallel across CPU cores (optional, requires pytest-xdist)
pip install pytest-xdist
pytest -n auto
```

---

## 📊 Test Coverage Matrix

| Test Suite | Test Function | Description | Test Data Strategy |
| :--- | :--- | :--- | :--- |
| `test_signup.py` | `test_signup` | Completes end-to-end registration flow with address, DOB, and preferences | Dynamic (`Faker` + UUID) |
| `test_signup.py` | `test_signup_with_duplicate_email` | Validates error message when registering with an existing account email | Dynamic name + `.env` Email |
| `test_login.py` | `test_login_logout` (Valid) | Successful login and subsequent user logout verification | Credentials from `.env` |
| `test_login.py` | `test_login_logout` (Invalid Pass) | Error validation when logging in with invalid password | Parametrized (`login_data.yaml`) |
| `test_login.py` | `test_login_logout` (Invalid Email) | Error validation when logging in with unregistered email | Parametrized (`login_data.yaml`) |
| `test_contact_us.py` | `test_contact_us_form_submission` | Form filling, file attachment upload, dialog confirmation & return navigation | Dynamic (`Faker`) + `samplefile.txt` |
| `test_products.py` | `test_products_page` | Validates product catalog visibility and single product details (price, brand, availability) | Live DOM elements |
| `test_products.py` | `test_search_products` | Searches product catalog by keyword and validates matching results | Keyword search (`"Blue"`) |
| `test_home_page.py` | `test_home_page_subscription_section` | Validates subscription input in the footer with email submission | Dynamic (`Faker`) |
| `test_test_cases.py` | `test_test_case_page_navigation` | Verifies navigation to the Test Cases documentation page | URL assertion |
| `test_cart_page.py` | `test_subscription_in_cart_page` | Verifies subscription succeeds from the Cart page footer | Dynamic unique email |

---

## 📈 Observability & Reporting

### HTML Test Reports
The framework is pre-configured with `pytest-html` via `pytest.ini`. After every run, an interactive report is saved at:
```text
reports/report.html
```
Open it in any modern browser to view pass/fail statistics, execution timing, failure call stacks, and embedded screenshots.

### Failure Screenshots
When a test fails, `conftest.py` automatically:
1. Captures a browser screenshot with disabled animations.
2. Saves the file under `screenshots/<test_name>_<timestamp>.png`.
3. Attaches the image directly into the corresponding test node in `reports/report.html`.

### Execution Logs
Every page interaction, navigation event, and assertion is tracked with timestamps:
- **Console**: Live stdout during runs.
- **Log File**: Appended to `logs/automation.log`.

---

## 🛠 Extending the Framework

### Adding a New Page Object
1. Create a new file in `pages/`, e.g., `cart_page.py`.
2. Subclass `BasePage` to inherit common wrapper methods:
   ```python
   from pages.base_page import BasePage

   class CartPage(BasePage):
       def __init__(self, page):
           super().__init__(page)
           self.checkout_btn = "a.check_out"

       def proceed_to_checkout(self):
           self.click(self.checkout_btn)
   ```

### Adding a New Test Case
1. Create or open a test file under `tests/`, e.g., `tests/test_cart.py`.
2. Use existing fixtures (`page` or `home_page`):
   ```python
   from pages.cart_page import CartPage

   def test_checkout_navigation(home_page):
       cart_page = CartPage(home_page.page)
       # Perform steps
       cart_page.proceed_to_checkout()
   ```

---

## 💡 Troubleshooting & Best Practices

- **Browser Window Mode**: Tests run with a visible browser by default for local debugging. Use `pytest --headless` for CI/CD runs without a desktop session.
- **Handling Alert Dialogs**: When interacting with JavaScript alerts/confirms, register an event listener *before* triggering the dialog:
  ```python
  self.page.once("dialog", lambda dialog: dialog.accept())
  ```
- **Dynamic File Paths**: Keep relative file references agnostic by using `Path(__file__).resolve()` as implemented in `yaml_reader.py`.
- **Git Hygiene**: Never commit `.env`, `logs/`, or `screenshots/` containing personal or ephemeral test data.
