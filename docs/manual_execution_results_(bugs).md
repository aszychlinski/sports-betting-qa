## 1. Balance does not update until after user refreshes page
Severity: High
Business impact: User is not correctly informed about their balance, which can lead to complaints
STR:
a) Log in as a test user that has positive balance
b) Place a bet
c) Verify if balance has been decreased by stake amount
Expected result: Balance is updated immediately after bet is accepted
Actual result: Balance is only updated after refreshing page

## 2. User can place bet larger than his balance, also while balance is negative
Severity: Critical
Business impact: Severe risk of abuse, bad PR, financial loss, regulatory scrutiny (AML, fiscal, etc.)
STR:
a) Log in as a test user that has positive balance 
b) Place a bet where the stake is either maximum (100) or equal to balance
c) Keep doing this until the sum of placed bets would exceed initial balance and do it 1-2 more times
d) Refresh page using F5 or similar
Expected result: API validation prevents user from betting more than remaining balance
Actual result: API validation appears missing and GUI validation only activates after manually refreshing page (see bug 1.), allowing user to keep placing bets
![Screenshot](./images/two.jpg)

## 3. Incorrect values displayed on bet success receipt modal
Severity: High
Business impact: Potentially gives users grounds to challenge service due to incomplete/misleading information
STR:
a) Log in as a test user
b) Fill out the bet slip and take note of values shown, particularly for payout and home/away
c) Finalise placing the bet
d) Compare values shown on bet success receipt modal with previously noted ones
Expected result: Values before and after placing the bet match
Actual result: Payout is incorrect, Home/Away are swapped
![Screenshot](./images/three.jpg)

## 4. Selection is missing on bet success receipt
Severity: High
Business impact: Potentially gives users grounds to challenge service due to incomplete/misleading information
STR:
a) Log in as a test user
b) Fill out the bet slip and take note of which selection was chosen
c) Finalise placing the bet
d) Check if selection is shown anywhere on bet success receipt modal
Expected result: Selection is shown on bet success receipt modal
Actual result: Selection is not shown on bet success receipt modal
![Screenshot](./images/four.jpg)

## 5. Past matches are displayed
Severity: Critical
Business impact: At minimum confusing users, at most allowing invalid bets to be created
STR:
a) Log in as test user, leaving default calendar range selected
b) Check if PAST matches/events are displayed
c) Check if it is possible to place a bet on them
Expected result: Past matches are not shown
Actual result: Past matches are shown and it is possible to bet on them
![Screenshot](./images/five.jpg)

## 6. Counter of displayed (filtered) matches stuck on arbitrary value (103)
Severity: Low
Business impact: Support receives more reports from users
STR:
a) Log in as test user
b) Perform some filtering, whether by Date or Odds
c) Check if the x in "Showing x matches" text changes to reflect amount of matches fitting filter criteria
Expected result: Value changes
Actual result: Value is always 103
![Screenshot](./images/six.jpg)

## 7. Odds slider can become "inverted" (min > max)
Severity: Low
Business impact: Users confused at first but should understand issue and apply their own workaround (ie. not break it)
STR:
a) Log in as test user
b) Go to odds filter
c) Try to set maximum odds higher than minimum, both via the slider and via the inputs
Expected result: "Odds (...) must reject invalid ranges with clear feedback"
Actual result: Odds widget does not reject invalid ranges and does so with no feedback
![Screenshot](./images/seven.jpg)

## 8. Validation limits max odds too low (10 instead of 1000)
Severity: Medium
Business impact: Some matches/events with high odds are not shown to users, resulting in less bets entered
STR:
a) Log in as test user
b) Go to odds filter
c) Try to set max odds to 1000, both using the slider and the input field
Expected result: Possible to set 1000 (as per requirement 3. "Business Rules")
Expected result: Possible to set no more than 10 max odds

## 9. Requirements incosistency regarding minimum stake
Severity: Trivial
Business impact: Negligible to none
STR:
a) Open Feature_Specification.pdf
b) Look at sections 3. and 4.
Expected result: Minimum stake consistent
Actual result: Minimum stake inconsistent
![Screenshot](./images/nine.jpg)

## 10. Balance resets to unexpected value
Severity: Trivial
Business impact: None, test environment quirk
STR:
a) Place some bets on user
b) Reset balance using endpoint
c) Compare with Swagger example value
Note: whether this constitutes a bug depends on whether the Swagger UI example is treated as authoritative documentation. To be confirmed with stakeholders.
Expected result: Resets to same value as Swagger example
Actual result: Resets to 120

## 11. Place bet response sends USD instead of EUR
Severity: TBD (Low if test environment issue, Medium-High if on prod)
Business impact: Depending on how deep the issue runs, the impact might be users complaining about "corrupted" bet history display, or (worse) financial errors when using the incorrect currency for calculations
STR:
a) Place a bet via the api
b) find currency field in response json
c) Compare with specification (section 5.3)
Expected result: `EUR` is returned
Actual result: `USD` is returned
![Screenshot](./images/eleven.jpg)
