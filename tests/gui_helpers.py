from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from .api_helpers import BettingAPI


class ClickingAPI:
    def __init__(self, env_config):
        self.env_config = env_config
        self.options = Options()
        self.api_client = BettingAPI(env_config)
        self.options.add_argument("--no-sandbox")
        self.options.add_argument("--disable-dev-shm-usage")
        self.options.add_argument("--disable-gpu")
        self.options.add_argument("--ignore-certificate-errors")
        self.options.add_argument("--ignore-ssl-errors")
        self.options.add_argument("--allow-running-insecure-content")
        self.options.add_argument("--headless")
        self.driver = webdriver.Chrome(options=self.options)
        self.driver.implicitly_wait(10)
