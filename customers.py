def main() ->None:
    customers: list[str] = ["austin", "john", "jojo"]

    customers.append("sarah")
    customers.append('cyon')  # add customer
    customers.remove("jojo")  # remove customer
    for customer in customers:
        print(customer)


if __name__=="__main__":
    main()