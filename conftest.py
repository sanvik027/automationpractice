import os
import re
import base64
from datetime import datetime
import pytest
from playwright.sync_api import sync_playwright
from pytest_html import extras

from pages.home_page import HomePage
from utils.config import Config
from utils.logger import get_logger
from utils.yaml_reader import read_yaml


@pytest.fixture(scope="function")
def page(request):
    logger = get_logger()
    env_name = request.config.getoption("--env")
    browser_name = request.config.getoption("--browser")

    logger.info(f"Running tests in {env_name} environment")
    logger.info(f"Starting Test: {request.node.name}")

    # Load environment configuration
    env_config = read_yaml("config", f"{env_name}.yaml")
    Config.BASE_URL = env_config["base_url"]
    logger.info(f"Base URL Loaded: {Config.BASE_URL}")

    with sync_playwright() as p:
        logger.info(f"Launching browser: {browser_name}")
        headless = request.config.getoption("--headless")

        if browser_name == "chromium":
            browser = p.chromium.launch(headless=headless)
        elif browser_name == "firefox":
            browser = p.firefox.launch(headless=headless)
        elif browser_name == "webkit":
            browser = p.webkit.launch(headless=headless)
        else:
            raise ValueError(f"Unsupported Browser: {browser_name}")

        context = browser.new_context()
        page = context.new_page()

        # Attach page instance to the test node for access in pytest hooks
        request.node.page = page

        yield page

        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Store report for each phase (setup, call, teardown)
    setattr(item, "rep_" + report.when, report)

    # Capture failure screenshot and attach to the HTML report
    if report.failed and not getattr(item, "_screenshot_captured", False):
        page = getattr(item, "page", None)
        if not page and hasattr(item, "funcargs"):
            if "page" in item.funcargs:
                page = item.funcargs["page"]
            elif "home_page" in item.funcargs:
                page = getattr(item.funcargs["home_page"], "page", None)

        if page:
            logger = get_logger()
            try:
                os.makedirs("screenshots", exist_ok=True)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                # Sanitize node name to create a valid cross-platform filename
                safe_name = re.sub(r'[\\/*?:"<>|\s]', "_", item.name)
                screenshot_filename = f"screenshots/{safe_name}_{timestamp}.png"

                # Capture full screenshot to disk
                screenshot_bytes = page.screenshot(
                    path=screenshot_filename,
                    timeout=5000,
                    animations="disabled"
                )
                item._screenshot_captured = True
                logger.info(f"Failure screenshot captured and saved: {screenshot_filename}")

                # Encode to Base64 so pytest-html can embed it cleanly in the report
                encoded_image = base64.b64encode(screenshot_bytes).decode("utf-8")

                extra = getattr(report, "extras", [])
                extra.append(extras.image(encoded_image, name="Failure Screenshot"))
                report.extras = extra

            except Exception as e:
                logger.error(f"Failed to capture failure screenshot: {e}")


def pytest_html_report_title(report):
    report.title = "Automation Exercise - Test Execution Report"


def pytest_configure(config):
    try:
        import pytest_metadata.plugin as metadata_plugin
        metadata = config.stash.get(metadata_plugin.metadata_key, None)
        if metadata is not None:
            metadata["Project Name"] = "Automation Exercise E2E Framework"
            metadata["Automation Tool"] = "Playwright Sync (Python)"
            metadata["Browser"] = config.getoption("--browser", default="chromium")
            metadata["Environment"] = config.getoption("--env", default="qa")
    except Exception:
        pass


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run the browser without a visible window"
    )

    parser.addoption(
        "--browser",
        action="store",
        default="chromium",
        help="Browser to use: chromium, firefox, webkit"
    )

    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Environment to use: qa, uat, prod"
    )


@pytest.fixture
def home_page(page):
    home_page = HomePage(page)
    home_page.navigate(Config.BASE_URL)
    home_page.verify_home_page_loaded()
    return home_page
