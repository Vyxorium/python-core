def main()-> None :
    customers : list[str] = ['rahul','arun','cyon']

    name = input('Enter customer name :').lower()

    if name in customers:
        print('Customer found !!')
    else :
        print( 'customer not found')


if __name__=='__main__':
    main()