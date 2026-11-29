import os
import sys
from typing import Iterator

import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

sys.path.insert(0, os.path.dirname(__file__))


@pytest.fixture
def chrome_driver() -> Iterator[WebDriver]:
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def firefox_driver() -> Iterator[WebDriver]:
    driver = webdriver.Firefox()
    yield driver
    driver.quit()
