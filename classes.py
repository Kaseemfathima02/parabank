from collections.abc import async_generator
from os import name


class school:
    name = "VMHSS"
    branch = 5
    country = "india"
    address = "kodungaiyur"
    mobile = "123456789"

    def review(self):
        print(self.name)
        print(self.branch)

    def location(self):
        print(self.country)
        print(self.address)

    def phonenumber(self):
        print(self.mobile)


c1 = school()
c1.review()

c2 = school()
c1.location()

c3 = school()
c3.phonenumber()

print(type(c1))


# construction
class office:
    def __init__(self, name, age, number):
     self.name = name
     self.age = age
     self.number = number


p1 = office("sam", 25, "1234567")
p2 = office("shree",26, "12345678")
p3 = office("fazi", 27, "123456789")

print(p1.name,p1.age,p1.number)
print(p2.name,p2.age,p2.number)
print(p3.name,p3.age,p3.number)
