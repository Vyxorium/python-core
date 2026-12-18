def main() -> None:

    customer = {
    "name" :"Rajya",
    "phone": "2345344534",
    "business":"abc store"
    }
    customer["business"] ='rajya enterprises'
    customer['city'] = 'thalore'
    print(f"customer :{customer['name']}")
    print(f"Phone :{customer['phone']}")
    print(f"Business :{customer['business']}")
    print(f"City :{customer['city']}")


if __name__ == "__main__":
    main()