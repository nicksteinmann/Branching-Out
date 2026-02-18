import json


def filter_users_by_name(name, users):
    filtered_users = [user for user in users if user["name"].lower() == name.lower()]

    for user in filtered_users:
        print(user)


def filter_users_by_age(start_age, end_age, users):
    filtered_users = []
    for user in users:
        if start_age < int(user["age"]) < end_age:
            filtered_users.append((user["name"], int(user["age"])))

    sorted_users = sorted(filtered_users, key=lambda x: x[1])
    for user, age in sorted_users:
        print(user, age)


def filter_users_by_email(email_to_search, users):
    for user in users:
        if user["email"].lower() == email_to_search.lower():
            print(f"{user["name"]} ID:{user["id"]} has this email: {user['email']}")


def start_filter_users():
    with open("users.json", "r") as file:
        users = json.load(file)

    filter_option = input(
        "What would you like to filter by? (Currently, only 'name', 'age' & 'email' are supported): ").strip().lower()

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(name_to_search, users)

    elif filter_option == "age":
        start_age = int(input("Enter a starting age: "))
        end_age = int(input("Enter an ending age: "))
        filter_users_by_age(start_age, end_age, users)

    elif filter_option == "email":
        email_to_search = input("Enter a email to filter users: ").strip()
        filter_users_by_email(email_to_search, users)

    else:
        print("Filtering by that option is not yet supported.")
