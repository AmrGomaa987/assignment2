
def split_email(email):
    parts = email.split("@")

    username = parts[0]
    domain = parts[1]

    print(f"Username: {username}")
    print(f"domain : {domain}" )


email = input("Enter your email: ")

split_email(email)
