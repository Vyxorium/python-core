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


if __name__ == "__main__":
    main()
