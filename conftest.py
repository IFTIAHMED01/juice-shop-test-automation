"""
Centralized Pytest Test Suite Configuration
OWASP Juice Shop - SQA and Test Automation Project

Purpose:
    Automatically categorize existing automated tests
    into smoke and regression testing suites.

    Enables selective test execution without duplicating
    test cases or modifying existing test logic.
"""

import pytest

# Define critical test cases for the smoke testing suite.
# Each tuple contains the test filename and function name.
SMOKE_TESTS = {
    # API Testing: Verify product retrieval.
    ("test_api.py", "test_get_products"),

    # API Testing: Verify successful user registration.
    ("test_api.py", "test_successful_user_registration"),

    # API Testing: Verify basket functionality.
    ("test_api.py", "test_add_product_to_basket"),

    # Selenium Testing: Verify homepage loading.
    ("test_juice_shop_selenium.py",
     "test_homepage_loads_successfully"),

    # Selenium Testing: Verify registration and login.
    ("test_juice_shop_selenium.py",
     "test_registration_and_login_workflow"),
}


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(config, items):
    """
    Automatically assign smoke and regression markers
    during the Pytest test collection phase.
    """

    for item in items:
        # Restrict categorization to the project's tests directory.
        if not item.path.is_relative_to(
            config.rootpath / "tests"
        ):
            continue

        # Include existing Pytest tests in the regression suite.
        item.add_marker(pytest.mark.regression)

        # Identify each test by filename and function name.
        test_key = (
            item.path.name,
            getattr(item, "originalname", None) or item.name,
        )

        # Include critical test cases in the smoke suite.
        if test_key in SMOKE_TESTS:
            item.add_marker(pytest.mark.smoke)