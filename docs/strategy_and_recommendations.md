# Strategy & Recommendations

## Why These Two Tests Were Automated

### E2E GUI Test — Core Bet Placement Journey

This test was chosen for two main reasons. The first is that the user flow it models represents the core revenue-producing user interaction, and as such, when constrained by only picking one test, this one gets the highest priority. The second reason is that manual testing discovered multiple issues visible during this flow, which further increases the ROI from this one test.

### API Test — Negative Balance Prevention

Manual testing revealed what appears to be total lack of API validation on user going into negative balance, and GUI validation working only when the user is being courteous, and cooperative, and refreshes the page to display their new balance. This kind of bug can lead to - euphemistically speaking - "a severe disruption of operations", particularly when having to remediate its effects. The test is written in such a way that once the issue is fixed, it can continue existing as a regression test without any changes (which doesn't mean it cannot be extended, if needed).

## What Was Left as Manual Only and Why

Why? 


![The number one reason is because you told me to.](./images/y.jpg)


**Filter UI behavior (odds slider inversion, calendar range)** - UI/UX bugs like this are possible to automate but typically low priority. Besides, having a person look at the website and the general UX experience often leads to finding more bugs (Pareto et al., 1906).

**Specification inconsistencies** - some observed behaviours, such as user resetting balance to a value other than anticipated, maximum odds validation (10 actual vs 1000 expected), minimum stake being €1.00 and €1.01 in the same specification. These are possibly quirks of the test environment, documentation etc., and should be consulted with stakeholders before automating.

**Issues easy and/or fast to test manually** - past matches being bettable, balance not refreshing, counter of displayed matches always 103... these should be automated too, eventually, but the ROI in automating them might be low compared to manual testing


## Recommendations for Scale

### 1. CI/CD Integration

The test suite should run automatically on every pull request because it is fast (around 15 seconds combined), self-resetting, and requires no external state beyond the test user's balance — which is already handled by `reset_balance()`. It should be easy to add to CI/CD workflows, as currently it's not even parametrised (just `pytest`). Headless Selenium is on by default.

### 2. Strengthen the API Test Layer

The feature specification's validation tables (sections 4.1–4.3) are essentially a test matrix waiting to be implemented. Each row maps directly to a parameterized API test case: stake below minimum, stake above maximum, invalid precision, non-numeric stake, missing `matchId`, unknown `matchId`, wrong HTTP method, missing `x-user-id` header, and so on. These tests could be fast, stable, and cover the contract between client and server precisely. Whether or not this should be done here or in unit tests, is another matter.

### 3. Test Data and User Isolation (allowing parallelisation)

The current setup shares a single user ID across all tests, meaning test runs can interfere with each other if run in parallel or if a previous run left the balance in a depleted state. The `reset_balance()` call at fixture initialization is a workaround for this. At scale, the right solution is one user ID per test session (or per test), with the test infrastructure responsible for provisioning and cleaning up users. If the API does not yet support this, it is worth raising with the backend team as a testability requirement.
