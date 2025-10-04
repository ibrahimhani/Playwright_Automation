class Help:
    def __init__(self,Page,Playwright):
        # Created a golbal variable to access accross the class
        self.page = Page
        self.playwright = Playwright

    def browse(self):
        self.page.goto("https://rahulshettyacademy.com/client/")

    def login(self,userEmail,userPassword):
        self.page.get_by_placeholder("email@example.com").fill(userEmail)
        self.page.get_by_placeholder("enter your passsword").fill(userPassword)
        self.page.get_by_role("button", name="Login").click()

    def add_order(self, userData):
        #Getting Token after Login
        api_context = self.playwright.request.new_context(base_url="https://rahulshettyacademy.com/")
        login_response = api_context.post(url="/api/ecom/auth/login",
                                          data = userData)
        token = login_response.json()["token"]
        #Adding to cart and asserting for cart add success
        addCart_response = api_context.post(url="/api/ecom/order/create-order",
                                            data={"orders": [{"country": "Australia",
                                                              "productOrderedId": "68a961459320a140fe1ca57a"}]},
                                            headers={"Authorization": token})
        assert addCart_response.json()["message"] == "Order Placed Successfully"
        #Returning the ordersID
        return addCart_response.json()["orders"]