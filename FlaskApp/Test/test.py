import requests

class Testcase:
    def __init__(self, testname):
        self.testname = testname
        self.passed = 0
        self.failed = 0
    
    def setup(self):
        print("Setting up the test case.")

    def teardown(self):
        print("Tearing down the test case.")

    def assertion(self):
        if self.testname == "Test1":
            print("Asserting Test1 conditions.")
            return True
        return False
    
    def assertion_string(self, expected, actual):
        return expected == actual
    

class APITestcase(Testcase):
    def __init__(self, url, username, password):
        super().__init__()
        self.url = url
        self.username = username
        self.password = password
        self.response = {} 
        self.status_code = None 
        self.response_json = None
        self.data = ""

    def get_api(self, endpoint):
        complete_url = f"{self.url}/{endpoint}"
        self.response = requests.get(complete_url)
        self.status_code = self.response.status_code
        self.response_json = self.response.json()
        return self.response_json
    
    def post_api(self, endpoint, data):
        complete_url = f"{self.url}/{endpoint}"
        self.response = requests.post(complete_url, data)
        self.status_code = self.response.status_code
        self.response_json = self.response.json()
        return self.response_json
    
    def assert_response(self, key):
        if key in self.response_json:
            return True
        return False
    
    def teardown(self):
        self.username = ""
        self.password = ""
        self.response = {}
        self.status_code = None
        self.response_json = None
        return super().teardown()
    
if __name__ == "__main__":
    test_api = APITestcase("https://google.com", "Divya", "Divya@123")
    test_api.setup()
    response = test_api.get_api("posts/1")
    print("GET Response:", response)
    assert_key = test_api.assert_response("title")
    print("Assertion for 'title' key:", assert_key)
    test_api.teardown()