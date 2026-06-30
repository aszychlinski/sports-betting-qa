# Sports Betting QA Assignment

## Setup

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

ChromeDriver must be installed and match your local Chrome version. Download from https://googlechromelabs.github.io/chrome-for-testing/

## Run

```
pytest
```

## Notes

- Tests run against https://qae-assignment-tau.vercel.app/
- The API test will report failures — this is expected, as it is designed to catch a known bug (negative balance prevention)
- The GUI test runs headless by default
