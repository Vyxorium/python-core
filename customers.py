def main() ->None:
    customers: list[str] = [
        "rahul",
        'raju', 
        'arun'
    ]

    customers.append('vishnu')
    customers.append('cyon') #add customer
    customers.remove ('raju') #remove customer 
    for customer in customers:
        print(customer)


if __name__=="__main__":
    main()