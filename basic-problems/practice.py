def sum_of_n_number(n):
    summ = 0
    sum_using_formula = 0
    for i in range(n+1):
        summ = summ + i
    
    sum_using_formula = n*(n+1)/2

    return {"sum":summ, "sum using formula":int(sum_using_formula)}

def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact = fact * i
    return fact

def even_odd(n):
    if n % 2 == 0:
        return print(n," is even")
    else:
        return print(n, " is odd")

def multiple_table(n):
    for i in range(1,6):
        print(n,"*",i,"=",n*i)

def prime_number(n):
    if n <= 1:
        return print(n," is not a prime number")
        
    for i in range(2,n):
        if n % i == 0:
            print(n,"is not a prime number")
            break
    else:
        print(n, "is a prime number")

def largest_second_largest(mylist):
    largest = mylist[0]
    second_largest = mylist[1]

    if second_largest > largest:
        largest, second_largest = second_largest, largest
    
    for i in mylist:
        if i > largest:
            second_largest = i
            largest = i
        elif second_largest > largest and i != largest:
            second_largest = i
    
    print(f"largest is {largest} and second largest is {second_largest}")


def sorting(mylist):
    length = len(mylist)

    for i in range(length):
        for j in range(length-i-1):
            if mylist[j] > mylist[j+1]:
                mylist[j], mylist[j+1] = mylist[j+1], mylist[j]
    print(mylist)

def duplicates(mylist):
    dup = []
    not_dup = []
    freq = {}

    for ele in mylist:
        if ele not in not_dup:
            freq[ele] = 1
            not_dup.append(ele)
        else:
            freq[ele] += 1
            dup.append(ele)
        
    print(dup,not_dup, freq)


if __name__ == '__main__':
    n = int(input("Enter the number "))
    my_list = [10,9,1,2,3,4,7,6,5,8,8,4,3,2]
    summ = sum_of_n_number(n)
    fact = factorial(n)
    even_odd(n)
    print("the factorial is",fact)
    print(summ)
    multiple_table(n)
    prime_number(n)
    largest_second_largest(my_list)
    sorting(my_list)
    duplicates(my_list)