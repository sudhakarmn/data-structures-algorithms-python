def multiplication_table(m,n):
    for i in range(1,m+1):
        print(f'{n} * {i} = {n*i}')

if __name__ == "__main__":
    rang = int(input("Enter the range "))
    n = int(input("Enter the number for multiplication "))
    multiplication_table(rang,n)