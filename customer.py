
class Customer:

    def __init__(self, name, mobile, city):
        self.name = name
        self.mobile = mobile
        self.city = city

    def get_details(self):
        return {
            "name": self.name,
            "mobile": self.mobile,
            "city": self.city
        }
