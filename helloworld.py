name = input("Enter your name: ")
print(f"Hello, {name}!")


user_details = {
    "name": "Maulik Chaudhary",
    "age": "27",
    "city": "Ahmedabad",
    "habits": ["coding", "traveling", "cooking"]
}

user_details.get('age', 'Age not found');
print(user_details.keys());
user_details_values = user_details.values();

print(f"User Details: {user_details}, Values: {user_details_values}");