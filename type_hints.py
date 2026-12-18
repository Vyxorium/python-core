#task 4 :python type hints 





def calculate_total(price: float ,quantity : int ) -> float :
    return price * quantity

def main() -> None :
    total = calculate_total(250 ,4)
    print(f"Total amount : $ {total:.2f}")

if __name__ =="__main__" :
    main()