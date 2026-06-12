import random
import string

# Function to generate password
def generate_password(length):
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    numbers = string.digits
    special_chars = string.punctuation

    # Combine all character sets
    all_characters = uppercase + lowercase + numbers + special_chars

    # Ensure at least one character from each category
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(numbers),
        random.choice(special_chars)
    ]

    # Fill the remaining length
    for _ in range(length - 4):
        password.append(random.choice(all_characters))

    # Shuffle the password characters
    random.shuffle(password)

    return "".join(password)

# Main Program
print("=== Password Generator ===")

length = int(input("Enter password length: "))

if length < 4:
    print("Password length should be at least 4.")
else:
    password = generate_password(length)
    print("\nGenerated Password:", password)