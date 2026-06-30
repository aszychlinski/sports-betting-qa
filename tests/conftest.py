import pytest
from types import SimpleNamespace
from .api_helpers import BettingAPI
from .gui_helpers import ClickingAPI

@pytest.fixture(scope="session")
def env_config():
    return SimpleNamespace(
        BASE_URL="https://qae-assignment-tau.vercel.app",
        USER_ID="candidate-zGJeZU8B7n",
        STARTING_BALANCE=120.00,
        CURRENCY="EUR",
        MIN_STAKE=1.00,
        MAX_STAKE=100.00,
        VERIFY=False,
    )


@pytest.fixture
def api_client(env_config):
    return BettingAPI(env_config)

@pytest.fixture
def gui_client(env_config):
    client = ClickingAPI(env_config)
    yield client
    client.driver.quit()
    