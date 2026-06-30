import pytest


def test_api_negative_balance_prevention(api_client):
    balance = api_client.get_balance()
    while balance >= api_client.env_config.MAX_STAKE:
        api_client.place_random_bet(stake=api_client.env_config.MAX_STAKE)
        balance = api_client.get_balance()
    last_bet = api_client.place_random_bet(stake=api_client.env_config.MAX_STAKE)
    pytest.assume(
        last_bet.status_code != 200, "Bet causing negative balance is accepted"
    )  # documentation does not say which 4xx code is desired
    pytest.assume(
        last_bet.json()["message"] == "Insufficient balance",
        f'Balance is negative: {last_bet.json()["balance"]}',
    )
