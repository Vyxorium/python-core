def calc(price :float ,discount :float) ->float:
    return price -(price *discount /100)

def main() -> None:
    org = 1000
    discount = 10
    final = calc(org ,discount)
    print(f"original price : ${org:d}\nDiscount : {discount :d}%\nFinal price : {final:.2f}")



if __name__ == "__main__":
    main()