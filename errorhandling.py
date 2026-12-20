def main() -> None:
    print(validate_customer("woodswiz", "2342124233"))


def valid_digit():
    # phone = input("enter a phone number :")
    if phone.isdigit():
        print("valid phone number")
    else:
        print("invalid phone number!")


def validate_customer(name: str, phone: str) -> bool:
    #    return bool(name.strip()) and phone.isdigit() and len(phone) == 10
    is_valid = True
    if len(name.strip()) < 3:
        print("Name must contain at least 3 characters !! ")
        is_valid = False
    if phone.isdigit() != True:
        print("Phone must contain digits only !!")
        is_valid = False
    if len(phone) != 10:
        print("phone must contain exactly 10 digits !")
        is_valid = False
    return is_valid


if __name__ == "__main__":
    main()
