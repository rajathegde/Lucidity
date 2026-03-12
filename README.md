Zomato Offer API Test Assignment

Setup Instructions

1. Start mock server
2. Start spring boot service
3. Install dependencies

pip install -r requirements.txt

Run tests

pytest -v --html=report.html --self-contained-html

Test Summary 

Total Tests: 8
Passed: 5
Failed: 3

Known Issues:

1. Percentage offer not applied correctly
2. Cart value becomes negative
3. Negative offer value accepted