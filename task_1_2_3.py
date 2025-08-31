#1
import random
import string

def password_generator():
    # ვეკითხებით პაროლის სიგრძეს
    length = input("შეიყვანეთ პაროლის სიგრძე(დადებითი რიცხვი): ")
    while not length.isdigit() or int(length) <= 0:
        print("გთხოვთ შეიყვანოთ დადებითი რიცხვი")
        length = input("შეიყვანეთ პაროლის სიგრძე(დადებითი რიცხვი): ")
    length = int(length)

    # მომხმარებლის პარამეტრები
    use_lower = input("გამოვიყენოთ პატარა ასოები? კი/არა: ") == "კი"
    use_upper = input("გამოვიყენოთ დიდი ასოები? კი/არა: ") == "კი"
    use_digits = input("გამოვიყენოთ რიცხვები? კი/არა: ") == "კი"
    use_symbols = input("გამოვიყენოთ სიმბოლოები? კი/არა: ") == "კი"

    # დაშვებული სიმბოლოების ბაზა
    allowed_custom_chars = ""
    if use_lower:
        allowed_custom_chars += string.ascii_lowercase
    if use_upper:
        allowed_custom_chars += string.ascii_uppercase
    if use_digits:
        allowed_custom_chars += string.digits
    if use_symbols:
        allowed_custom_chars += string.punctuation

    # მომხმარებლის მიერ დამატებული სიმბოლოები
    custom_symbols = ""
    if allowed_custom_chars:
        while True:
            custom_symbols = input("ჩაწერეთ დამატებითი სიმბოლოები, თუ გსურთ (თუ არა, დააჭირეთ Enter): ")
            if all(ch in allowed_custom_chars for ch in custom_symbols):
                break
            else:
                print("დამატებითი სიმბოლოები უნდა იყოს მხოლოდ არჩეული კატეგორიებიდან!")
    else:
        print("არცერთი კატეგორია არ აგირჩევიათ, მხოლოდ დამატებითი სიმბოლოების გამოყენება შეუძლებელია!")
        return

    # ვაგენერირებთ სიმბოლოების ბაზას
    characters = allowed_custom_chars + custom_symbols

    # თუ არცერთი კატეგორია არ აირჩია
    if not characters:
        print("პაროლის გენერაცია შეუძლებელია! გთხოვთ აირჩიოთ მინიმუმ ერთი კატეგორია.")
        return
    # პაროლის გენერაცია
    password = ''.join(random.choice(characters) for _ in range(length))
    print(f"\nშენ მიერ აგენერირებული პაროლია: {password}")

password_generator()

#2
def evaluate_password(password: str):
    score = 0

    # სიგრძე
    if len(password) < 6:
        score += 0
    elif 6 <= len(password) <= 8:
        score += 1
    elif 9 <= len(password) <= 12:
        score += 2
    else:
        score += 3

    # ციფრები
    digits = sum(ch.isdigit() for ch in password)
    if digits == 0:
        score += 0
    elif digits <= 2:
        score += 1
    else:
        score += 2

    # სიმბოლოები
    special_chars = sum(ch in string.punctuation for ch in password)
    if special_chars == 0:
        score += 0
    elif special_chars <= 2:
        score += 1
    else:
        score += 2

    # დიდი/პატარა ასოები
    has_lower = any(ch.islower() for ch in password)
    has_upper = any(ch.isupper() for ch in password)
    if has_lower and has_upper:
        score += 2
    elif has_lower or has_upper:
        score += 1

    # --- 6. შეფასება ---
    if score <= 3:
        strength = "Weak"
    elif score <= 6:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength

password = input("შეიყვანეთ თქვენი პაროლი: ")
score, strength = evaluate_password(password)
print(f"პაროლის ქულა: {score}/10 → {strength}")

#3
def fibonacci():
    while True:
        n = input("შეიყვანეთ ფიბონაჩის რიგის სიგრძე(მხოლოდ რიცხვითი მნიშვნელობა): ")
        if not n.isdigit() or int(n) <= 0:
            print("შეიყვანეთ მხოლოდ დადებითი რიცხვი")
        else:
            n = int(n)
            break

# ფიბონაჩის რიგის გენერაცია
    f_list = []
    for i in range(n):
        if i == 0 or i == 1:
            f_list.append(1)
        else:
            f_list.append(f_list[-1] + f_list[-2])  
    print(f"ფიბონაჩის რიგი სიგრძით {n}: {f_list}")

# ვიძახებთ ფუნქციას
fibonacci()

