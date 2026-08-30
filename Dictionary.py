# Student ID: K240945
# Name: Cassandra Noeribelle Dejucos

# create (empty) dictionary to store student details
students = {}

# student details
students["K23100"] = {
    "name": "Kim Juhoon",
    "dob": "2005-01-03",
    "email": "kjuhoon@student.kent.edu.au",
    "phone": "+61 415 634 001",
    "address": "123 Diva Rd, Sydney NSW 2000",
    "course": "Engineering"
}

students["K23105"] = {
    "name": "James Chao",
    "dob": "2005-10-14",
    "email": "jameschao@student.kent.edu.au",
    "phone": "+61 234 567 819",
    "address": "67 Boom Lane, Sydney NSW 2000",
    "course": "Biology"
}

# to print/display details
for student_id, details in students.items():
    print(f"Student ID: {student_id}")
    print(f"Name: {details['name']}")
    print(f"Date of Birth: {details['dob']}")
    print(f"Email: {details['email']}")
    print(f"Phone Number: {details['phone']}")
    print(f"Address: {details['address']}")
    print(f"Course: {details['course']}")
    print()