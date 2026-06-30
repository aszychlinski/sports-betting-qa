import pytest
from betting_page import BettingPage

def test_E2E_GUI_journey(gui_client):
    betting_page = BettingPage(gui_client.driver)
    betting_page.navigate_to_betting_page(gui_client.env_config.USER_ID)
    betting_page.click_match_and_selection_button(1, 'hOmE')
    stake = gui_client.env_config.MIN_STAKE
    betting_page.enter_stake(stake)
    bet_slip_potential_payout = betting_page.validate_potential_payout_before_bet()
    displayed_balance_before_bet = betting_page.get_displayed_balance()
    betting_page.click_place_bet()
    success_receipt_potential_payout = betting_page.validate_potential_payout_after_bet()
    displayed_balance_after_bet = betting_page.get_displayed_balance()

    pytest.assume(bet_slip_potential_payout == success_receipt_potential_payout, 
    f"Payout on bet slip: {bet_slip_potential_payout} != payout on success receipt: {success_receipt_potential_payout}")
    
    pytest.assume(displayed_balance_before_bet != displayed_balance_after_bet,
    f"Balance unchanged before and after bet: {displayed_balance_before_bet}")

    pytest.assume(displayed_balance_after_bet == (displayed_balance_before_bet - stake),
    f"Today I learned, that: {displayed_balance_before_bet} - {stake} = {displayed_balance_after_bet}")
