def sum_of_number(n):
    my_sum = 0
    for i in range(n+1):
        my_sum = my_sum + i
    print(my_sum)


if __name__ == "__main__":
    n = int(input("Enter the number "))
    sum_of_number(n)


def sum_of_number_using_eq(n):
    n = (n*(n+1)/2)
    print("using formula",int(n))

if __name__ == "__main__":
    n = int(input("Enter the number using formula "))
    sum_of_number_using_eq(n)