### 1. User can place a bet when they have enough balance
Priority: Critical
Risk rationale: Failure directly impacts profitability and also has moderate reputation loss potential

a) Log in with a test user who has balance >= 1
b) Pick a match and selection
c) Input a stake that is between 1 and 100 and also lower than user's balance
d) Click "Place Bet"
e) Verify that bet receipt appears with text "Bet Placed Successfully"!
f) Verify that user's balance is immediately lowered by the stake amount

### 2. User cannot place a bet when they do not have enough balance
Priority: Critical
Risk rationale: Failure has catastrophically open-ended financial and reputational consequences, possibly requiring a prod rollback and/or potentially inviting regulatory scrutiny

a) Log in with a test user who has balance < 100
b) Pick a match and selection
c) Input a stake that is > user's balance
d) Verify that it is not possible to finalise purchasing a bet in this situation

### 3. Bet receipt displays correct information
Priority: High
Risk rationale: Failure has risk of reputation loss (bad PR) and also increased support load as users contest their bets

a) Log in with a test user who has balance >= 1
b) Pick a match and selection
c) Input a stake that is within the means of the user
d) Take note of bet parameters such as Home/Away, Selection, Odds
e) Click "PLACE BET"
f) Verify that the data on the "Bet Placed Successfully!" modal matches the pre-bet data

// 1 and 3 are purposefully split because this atomicity allows both issues to be found
// one long E2E test might stop after finding only one of them

### 4. Input validation on stake field complies with requirements
Priority: Medium
Risk rationale: Out-of-bounds stake values would probably still be stopped by API validation, but with weird/undefined/erroneous GUI behaviours, which leads to user complaints

a) Log in with a test user who has balance > 100
b) Pick a match and selection
c) Try, in turn, inputting these values into the STAKE input (some of these require copypasting): 
expected result: ✅ validation approved, ❌ validation disapproved, PLACE BET disabled
- -0.01 ❌
- 0 ❌
- 0.99 ❌
- 1 ✅
- 100 ✅
- 100.01 ❌
- 1000 ❌
- NaN ❌
- null ❌
- abcd ❌

### 5. Calendar prevents user from selecting past dates
Priority: Medium in practice, Critical in theory
Risk rationale: API validation would probably stop bets on PAST matches, but still it would be a mess. Worst case scenario is when users can bet on PAST matches knowing the outcome, and then server immediately validates the bet. Practical risk seen as lower due to reusable, modular calendars.

a) Log in to a test user
b) Click 📆 in top left
c) Try to set a date range that is in the past
d) Verify that no matches appear (if they do: verify user cannot place bet on them)
e) Verify that the ALL button in calendar does not set past dates, but rather "starting today"

### 6. Odds dropdown sanity check
Priority: Low
Risk rationale: Moderate-to-low reputation loss risk, low profitability impact (most users will figure out to not do this)

a) Log in to a test user
b) Click 📈 in top left (next to 📆)
c) Verify Min and Max validation works as expected (1 <= value <= 10)
d) Verify Reset button resets
e) Verify the slider cannot be "inverted" (max value lower than min)
