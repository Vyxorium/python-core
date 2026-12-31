def using_write() -> None:

    with open("customers.txt", "w") as file:
        file.write("emily - 304293400\n")
        file.write("john - 000000000\n")
        file.write("anie - 234242343\n")
        print("customer data saved successfully !!!")

    # def get_3customer_data() -> None:
    with open("customers.txt", "r") as file:
        first_customer = file.readline()
        print(f"first customer :{first_customer}")
        print(f"second customer:{file.readline()}")
        print(f"third customer:{file.readline()}")


def filenotfound_errorhandle() -> None:
    try:
        with open("customers.txt", "r") as file:
            for line in file:
                print(line.strip())
    except FileNotFoundError:
        print("customer file not found !!")


def save_customer(name: str, phone: str, business: str) -> None:
    try:
        with open("customers.txt", "a") as file:
            file.write(f"name:{name},phone:{phone},business:{business}\n")
            print("saved the customer record !!")
    except FileNotFoundError:
        print("file not found ")


def validate_customer(name: str, phone: str) -> bool:
    valid = True
    if len(name.strip()) < 3:
        print("name must contain at least 3 characters!!")
        valid = False
    if not phone.isdigit():
        print("the phone number must be digits")
        valid = False
    if len(phone) != 10:
        print("phone number must contain 10 digits !!")
        valid = False
    return valid


def add_customer(name: str, phone: str, business: str) -> None:
    name = name.strip()
    phone = phone.strip()
    if not customer_exists(name):
        if validate_customer(name, phone):
            save_customer(name, phone, business)
        else:
            print("customer not saved because validation failed !!")
    else:
        print("customer already exists !!!")


def load_customer() -> list[dict[str, str]]:
    customers = []
    with open("customers.txt", "r") as file:
        for line in file:
            line = line.strip()
            customer = {}

            for pair in line.split(","):
                key, val = pair.split(":", 1)
                customer[key] = val
            customers.append(customer)
        return customers


def customer_exists(name: str) -> bool:
    with open("customers.txt", "r") as file:
        for line in file:
            line = line.strip()
            if line.startswith(f"name:{name}"):
                return True
        return False


def search_customer(customers: list[dict[str, str]], name: str) -> None:
    for customer in customers:
        if customer["name"].lower() == name.lower():
            print("\ncustomer found !!")
            print(customer)
            return
    print("Customer not found ")


def update_customer_phone(
    customers: list[dict[str, str]], name: str, new_phone: str
) -> bool:
    for customer in customers:
        if name.lower() == customer["name"].lower():
            customer["phone"] = new_phone
            print(f"updated customer detail: \t{customer}")
            return True
    print("Customer not found !!")
    return False


def main() -> None:
    customer = load_customer()
    update_customer_phone(customer, "emily", "000000000")
    update_customer_phone(customer, "jonh", "233333333")
    print(customer)


if __name__ == "__main__":
    main()
