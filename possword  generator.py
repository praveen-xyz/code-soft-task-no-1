import random
import string

def generate_password(length=12):
    if length < 4:
        return "Length must be at least 4!"

   
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    all_chars = string.ascii_letters + string.digits + string.punctuation
    password += [random.choice(all_chars) for _ in range(length - 4)]

    
    random.shuffle(password)
    return ''.join(password)

length = int(input("Enter password length: "))
print("Generated Password:", generate_password(length))
