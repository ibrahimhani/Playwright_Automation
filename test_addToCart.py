from configFile.config import Help
from playwright.sync_api import Page, Playwright, expect
import pytest, json

with open(r"E:\python_selenium\Playwright_Framework\user_Data.json") as f:
    data = json.load(f)

#Based on the value in data["user_data"] list, the test case will run multiple times
#The parametrize function inejcts each value of list into mentioned parameter name of test method
@pytest.mark.parametrize("userData", data["user_data"])
def test_addToCart(page: Page, playwright: Playwright, userData):
    #Sending parameter page and playwright to config files constructor
    obj_help = Help(page, playwright)
    #Opening browser and going to website
    obj_help.browse()
    #Inserting Username and Password from Json file into UI
    obj_help.login(userData["userEmail"], userData["userPassword"])
    # Adding order using API call from config file and sending userData for api login to get token, which is used in making an order
    orderID = obj_help.add_order(userData) # After an order placement orderID is generated, storing it in a variable
    print(orderID)
    #Checking wether the added order is present in UI or not based on the orderID, if it's present in UI or not
    page.get_by_role("button",name="ORDERS").click()
    item = page.locator("//tbody/tr/th").filter(has_text=orderID[0])
    expect(item).to_be_visible()