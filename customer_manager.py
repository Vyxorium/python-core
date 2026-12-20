def main() -> None:
    customers: list[dict[str, str]] = [
        {"name": "emily", "phone": "92340203432", "business": "abc store"},
        {"name": "baron", "phone": "2423234234", "business": "xyz shop"},
    ]
    customers.append({"name": "jaye", "phone": "342384", "business": "dfksfj"})
    customers += [{"name": "mike", "phone": "dfs84fgd", "business": "hjghjsfj"}]
    print_customer(customers)

    search_customer(customers, "emily")

    update_customer_phone(customers, "emily", "11100101011")
    search_customer(customers, "john")

    add_customer(customers, "emily", "2342342", "abci")
    add_customer(customers, "sophia", "203024023", "yyyyy")
    print_customer(customers)
def print_customer(customers: list[dict[str, str]]) -> None:
    for customer in customers:
        print(
            f"name : {customer['name']}\n phone: {customer['phone']}\nbusiness:{customer['business']}"
        )
        print("--------------------------")
    print("===============================")


def update_customer_phone(
    customers: list[dict[str, str]], name: str, new_phone: str
) -> None:
    print(f"\n\n update on customer :: {name:s}-------------")
    for customer in customers:
        if customer["name"] == name:
            customer["phone"] = new_phone
            print_customer(customers)
            return
    print("customer does not exists ! ")


def search_customer(customers: list[dict[str, str]], name: str) -> None:
    print("\n\nperforming search customer:", name)
    for customer in customers:
        if customer["name"] == name:
            print("\tcustomer found :")
            print(customer)
            return
    print("search performed but customer not found !!")

def add_customer(
    customers: list[dict[str, str]], name: str, phone: str, business: str
) -> None:
    for customer in customers:
        if customer["name"] == name:
            print(f"\n\n\nthe customer {name:s} already exists")
            return
    customers.append({"name": name, "phone": phone, "business": business})
    print(f"customer {name:s} added successfully!!")
    print(customers[-1])

if __name__ == "__main__":
    main()
