def main() -> None:
    with open("customers.txt", "r") as file:
        data = file.read()
        print("using read():\n")
        print(data)
        file.seek(0)
        data = file.readlines()
        print("\n using readlines() :")
        print(data)


if __name__ == "__main__":
    main()
