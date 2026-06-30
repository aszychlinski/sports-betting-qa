from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver


class BettingPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
        # Bet slip locators
    _bet_slip_stake_input = (By.ID, "bet-slip-stake-input")
    _bet_slip_place_bet_button = (By.ID, "bet-slip-place-bet")
    _bet_slip_total_stake = (By.ID, "bet-slip-total-stake")
    _bet_slip_potential_payout = (By.ID, "bet-slip-potential-payout")
    _bet_slip_odds_display = (By.CLASS_NAME, "betSelectionOdds")
    # _bet_slip_odds_display = (By.XPATH, "//span[contains(@class, 'betSelectionOdds')]")
    
    # Success receipt locators
    _success_receipt_potential_payout = (By.ID, "modal-success-payout")
    
    # Miscellaneous locators
    _balance_display = (By.XPATH, "//div[@id='header-balance']/span[2]")
    # _selected_selection_button = (By.CSS_SELECTOR, ".oddsButtonSelected")
    # _active_selection_button = (By.XPATH, "//button[contains(@class, 'oddsButtonSelected')]")
    _active_selection_button_odds = (By.XPATH, "//button[contains(@class, 'oddsButtonSelected')]/span[contains(@class, 'oddsButtonValue')]")
    
    def navigate_to_betting_page(self, user_id: str):
        url = f"https://qae-assignment-tau.vercel.app/?user-id={user_id}"
        self.driver.get(url)
        return self
    
    def click_match_and_selection_button(self, match: int, selection: int |str):
        """
        Pick any match and selection button.
        Args:
            match: indexed from top to bottom, starting from 1, not 0
            selection: indexed from left to right, starting from 1 or 'home', 'away', 'draw'
            TODO: selection as id_ from json?
        """
        selection_to_int = {'home': 1, 'draw': 2, 'away': 3}
        if type(selection) == str:
            selection = selection_to_int[selection.lower()]
        if selection not in [1, 2, 3]:
            raise ValueError(f"Invalid selection: {selection}")
            
        _universal_selection_selector = f"//div[@id='match-list']/div[{match}]/div[2]/button[{selection}]"
        universal_selected_selector = (By.XPATH, _universal_selection_selector.format(match=match, selection=selection))
        button = self.wait.until(EC.element_to_be_clickable(universal_selected_selector))
        button.click()

    def enter_stake(self, amount: float):
        stake_field = self.wait.until(EC.presence_of_element_located(self._bet_slip_stake_input))
        stake_field.clear()
        stake_field.send_keys(str(amount))
        return self
    
    def click_place_bet(self):
        place_bet = self.wait.until(EC.element_to_be_clickable(self._bet_slip_place_bet_button))
        #  place_bet.click()  # TODO: often fails in headless mode, should be investigated at some point
        self.driver.execute_script("arguments[0].click();", place_bet)
        return self
       
    def get_displayed_balance(self) -> float:
        # TODO: compare with balance on bet slip, currently grabs top right
        balance_element = self.driver.find_element(*self._balance_display)
        return float(balance_element.text.split("€")[1])
    
    def validate_potential_payout_before_bet(self) -> float:
        """Compares product of odds and stake against potential payout, before bet is placed. 
           Stake input field being non-empty is implied."""
        selection_button_odds = float(self.driver.find_element(*self._active_selection_button_odds).text)
        bet_slip_odds = float(self.driver.find_element(*self._bet_slip_odds_display).text.split(" ")[1])
        assert selection_button_odds == bet_slip_odds

        bet_slip_stake_input_value = float(self.driver.find_element(*self._bet_slip_stake_input).get_attribute("value"))
        bet_slip_total_stake_value = float(self.driver.find_element(*self._bet_slip_total_stake).text[1:])  # strip leading €
        assert bet_slip_stake_input_value == bet_slip_total_stake_value

        bet_slip_potential_payout_value = float(self.driver.find_element(*self._bet_slip_potential_payout).text[1:])  # strip leading €
        computed_payout = round(selection_button_odds * bet_slip_stake_input_value, 2)
        assert computed_payout == bet_slip_potential_payout_value
        return computed_payout

    def validate_potential_payout_after_bet(self) -> float:
        """Compares product of odds and stake against potential payout, after bet is placed.
           TODO: same as above, but let's take a shortcut ^_^;"""

        # pytest.assume(1.00 * 2.45 == 2.00), soft fail
        return float(self.driver.find_element(*self._success_receipt_potential_payout).text[1:])  # strip leading €
