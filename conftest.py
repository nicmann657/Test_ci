import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def runit():
    options = Options()
    # Key: Enable new headless mode (CI environments have no display)
    options.add_argument("--headless=new")
    # Required for running as root in GitHub Actions, otherwise Chrome sandbox will block startup
    options.add_argument("--no-sandbox")
    # CI environments have limited shared memory, prevents crashes
    options.add_argument("--disable-dev-shm-usage")
    # Disable GPU, no graphics card in headless environments
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()