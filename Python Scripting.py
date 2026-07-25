from datetime import date

currentDate = date.today();

employees = {
    1001:{
        "Name": "Paul",
        "DepartmentID": 20,
        "Birthday": date(1991, 7, 30),
        "HireDate": date(2020, 1, 15), #January 15, 2020
    },

    1002:{
        "Name": "Merlot",
        "DepartmentID": 10,
        "Birthday": date(2019, 4, 30),
        "HireDate": date(2020, 1, 15), #January 15, 2020
    },
    1003:{
        "Name": "Brenda",
        "DepartmentID": 50,
        "Birthday": date(1990, 8, 4),
        "HireDate": date(2021, 2, 15), #February 15, 2020
    }
}

departments = {
    10: "CEO",
    20: "Engineering",
    30: "Sales",
    40: "Marketing",
    50: "Human Resources",
    60: "Finance",
    70: "Legal",
    80: "Operations",
    90: "IT",
    100: "Customer Service",
    110: "Research and Development",
    120: "Product Management",
    130: "Business Development",
    140: "Public Relations",
    150: "Quality Assurance",
    160: "Training and Development",
    170: "Facilities Management",
    180: "Security",
    190: "Logistics",
    200: "Procurement",
    210: "Compliance",
    220: "Strategy",
    230: "Investor Relations",
    240: "Corporate Communications",
}


def printRole(person):
    return person["Name"];

def calculateAge(person):
    today = date.today();
    birthday = person["Birthday"];
    age = today.year - birthday.year;
    if(today.month, today.day) < (birthday.month, birthday.day):
        age -= 1;
    return age;

def calculateTenure(person):
    today = date.today();
    hireDate = person["HireDate"];
    tenure = today.year - hireDate.year;
    if(today.month, today.day) < (hireDate.month, hireDate.day):
        tenure -= 1;
    return tenure;


for employeeID, employee in employees.items():
    name = employee["Name"];
    age = calculateAge(employee);
    tenure = calculateTenure(employee);
    department = departments[employee["DepartmentID"]];

    if employee["DepartmentID"] == 10:
       message = name + " is " + str(age) + " years old. She works as the " + department + ". She has been with the company for " + str(tenure) + " years.";
    elif employee["DepartmentID"] == 20:
        message = name + " is " + str(age) + " years old. They work in the " + department + " department and have been with the company for " + str(tenure) + " years.";
    elif employee["DepartmentID"] == 50:
        message = name + " is " + str(age) + " years old. She works in the " + department + " department and have been with the company for " + str(tenure) + " years.";
    print(message);


