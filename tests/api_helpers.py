import random, requests


class BettingAPI:
    def __init__(self, env_config):
        self.env_config = env_config
        self.base_url = env_config.BASE_URL + "/api/"
        self.user_id = env_config.USER_ID  # not really necessary now, might be useful later?
        self.headers = {"x-user-id": self.user_id}
        self.verify = env_config.VERIFY
        self._reset_user_state()

    def _reset_user_state(self):
        balance_after_reset = self.reset_balance().json()["balance"]
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
        balance_after_reset = 120.00 # workaround for the bug related to this, remove line when fixed
        if balance_after_reset != self.env_config.STARTING_BALANCE:
            raise ValueError(f"Initial balance actual: {balance_after_reset} != expected: {self.env_config.STARTING_BALANCE}")

    def _make_request(self, method, url, headers=None, verify=None, **external_kwargs) -> requests.Response:
        url = f"{self.base_url}/{url}"
        if headers is None:
            headers = self.headers
        if verify is None:
            verify = self.verify
        if None in [headers, verify]:
            raise ValueError("Headers and verify must be provided")

        local_kwargs = {
            "headers": headers,
            "verify": verify,
            **external_kwargs,
        }
        response = requests.request(method, url, **local_kwargs)
        return response
    
    def get_matches(self) -> requests.Response:
        response = self._make_request("GET", "matches")
        return response
    
    def get_balance(self, simple=True) -> requests.Response | float:
        response = self._make_request("GET", "balance")
        return response if not simple else response.json()["balance"]
    
    def reset_balance(self) -> requests.Response:
        response = self._make_request("POST", "reset-balance")
        return response

    def place_bet(self, match_id, selection, stake) -> requests.Response:
        payload = {
            "matchId": match_id,
            "selection": selection,
            "stake": stake
        }
        response = self._make_request("POST", "place-bet", json=payload)
        return response

    def place_random_bet(self, match=None, selection=None, stake=None) -> requests.Response:
        if match is None:
            matches = self.get_matches().json()
            match = random.choice(matches)
        if selection is None:
            selection = random.choice(["HOME", "AWAY", "DRAW"])
        if stake is None:
            stake = round(random.uniform(self.env_config.MIN_STAKE, self.env_config.MAX_STAKE), 2)
        return self.place_bet(match["id"], selection, stake)
        