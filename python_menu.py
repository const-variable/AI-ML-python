
user_preference = input("Enter your preference (veg/nonveg) and availability (yes/no) separated by a space: ");

menu = {
    "option1": ["Hazelnut cold coffee", "veg", "yes"],
    "option2": ["French fries", "veg", "yes"],
    "option3": ["Chicken burger", "nonveg", "no"],
}

for option, details in menu.items():
    user_input_split = user_preference.split();

    if details[1] == user_input_split[0] and details[2] == user_input_split[1]:
        print(f"{option}: {details[0]} is a {user_input_split[0]} option and is {user_input_split[1]}.")
