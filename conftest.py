
"""
Centralized Pytest Test Suite Configuration
OWASP Juice Shop - SQA and Test Automation Project

Purpose:
    Automatically categorize critical automated test cases
    as smoke tests using Pytest markers.

    This enables selective test execution without modifying
    individual test files or duplicating existing test logic.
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

    # Selenium Testing: Verify application homepage loading.
    ("test_juice_shop_selenium.py", "test_homepage_loads_successfully"),

    # Selenium Testing: Verify registration and login workflow.
    ("test_juice_shop_selenium.py", "test_registration_and_login_workflow"),
}


def pytest_collection_modifyitems(items):
    """
    Automatically assign smoke markers to selected test cases
    during the Pytest test collection phase.
    """

    for item in items:
        # Identify each test using its filename and function name.
        test_key = (
            item.path.name,
            getattr(item, "originalname", None) or item.name,
        )

        # Assign the smoke marker to critical test cases.
        if test_key in SMOKE_TESTS:
            item.add_marker(pytest.mark.smoke)