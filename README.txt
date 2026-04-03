Automated Testing for Adnabu Store

This project contains automated tests for the Adnabu Store Shopify website using Selenium WebDriver, Python, and pytest with a Page Object Model (POM) structure.

Project Overview
-----------------
Goal: Automate login, search, product selection, and cart functionality for Adnabu Store.
Framework: Python + Selenium + pytest + pytest-html
Design Pattern: Page Object Model (POM) for maintainability and reusability.

Prerequisites- Before running tests, ensure the following are installed:
------------------------------------------------------------------------
Python 3.8+ – Python Download
Google Chrome – Latest version

Install dependencies:
---------------------
pip install -r requirements.txt

requirements.txt contains:
--------------------------
selenium
pytest
pytest-html


Project Structure
-----------------
adnabu_automation/

pages/
	base_page.py
	home_page.py
	login_page.py
	product_page.py 
	search_result_page.py
	your_cart_page.py

tests/ 
	test_add_to_cart.py  

reports/ 

conftest.py
pytest.ini 
requirements.txt 
                                

Test Structure
--------------
Login Test – Authenticates the store user using password.
Search & Product Test – Searches for a product, selects the first item, and adds to the cart.
Cart Test – Validates product quantity, total cost, and allows adding more items.

Test Script Flow:
------------------
Open website
Login with password
Search for a product (e.g., “Snowboard”)
Select first product from results
Add product to cart
Validate product details, quantity, and total cost


Running test
------------
Run test:
pytest tests/test_add_to_cart.py

Run all tests:
pytest tests/

Run tests with HTML report:
pytest tests/ --html=reports/report.html --self-contained-html

HTML Reports
------------
Reports are generated using pytest-html.
Reports include:
Test names and status (Passed / Failed / Skipped)
Execution timestamps
Screenshots for failed test

Features
--------
Assertions: Used to check whether a condition is true.

Waits: WebDriverWait for stable and dynamic wait.

Page Object Model: Keeps locators and actions organized in pages/.

Debugging: Chrome will remain open for debugging (detach=True in conftest.py).

Reports: Reports will be generated automatically in the reports/ folder.