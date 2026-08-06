from datetime import datetime
#my info

name=input("Whats your name?: ")
gender=input("Whats your gender?: ")
DOBinput= input("Whats your Date of birth?(YYYY-MM-DD): ")
bloodgroup=input("Whats your blood type?: ")
nationality=input("Which country are you from: ")
height= float(input("Whats your height(in meters)?: "))
weight= float(input("Whats your weight(in kilogram)?: "))
address= input("Whats your current address: ")

BMIcal= weight / (height ** 2)

dob = datetime.strptime(DOBinput, "%Y-%m-%d").date()
today = datetime.today().date()
age=age = today.year - dob.year

print("\nYOUR INFORMATION\n")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Gender: {gender}")
print(f"Address: {address}")
print(f"Blood Type: {bloodgroup}")
print(f"Nationality: {name}")
print(f"BMI: {BMIcal:.2f}")






