# excel reading
# pip install openpyxl

# load workbook (load means existing data should be loaded)
# from selenium.tablee import rows

from openpyxl import load_workbook

work = load_workbook("testdata1.xlsx")
s = work["Sheet1"]  # select sheet
no = s["A2"].value  # read specific cell
name = s["B2"].value
mobile = s["C2"].value
age = s["F2"].value
# print(no)
# print(name)
# print(mobile)
# print(age)

from openpyxl import Workbook

# Read all data
# s= work.active
# for row in s.iter_rows(values_only=True):
#     print(row)

# Write data
from openpyxl import Workbook

work1 = Workbook()
sheet1 = work1.active
sheet1["A1"] = "Name"
sheet1["B1"] = "Password"
sheet1["C1"] = "PhoneNo"
sheet1["D1"] = "Email"

sheet1["A2"] = "admin"
sheet1["B2"] = "admin12345"
sheet1["C2"] = "987654321"
sheet1["D2"] = "sam1234@gmail.com"
work1.save("test.xlsx")
