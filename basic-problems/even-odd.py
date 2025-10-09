def even_odd(n):
    if n % 2 == 0:
        return print(f'{n} is even')
    else:
        return print(f'{n} is odd')

if __name__ == "__main__":
    n = int(input("Enter a number "))
    even_odd(n)