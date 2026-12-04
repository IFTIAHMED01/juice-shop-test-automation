import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    if os.getenv("GITHUB_ACTIONS") == "true":
      options.binary_location = "/usr/bin/google-chrome"
    else:
      options.binary_location = "/home/codespace/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)

    yield browser

    browser.quit()