print("hello everyone, lets check a no is even or odd")
n = int(input("enter a no. to check even or odd:"))
if n >= 0:
    if n % 2 == 0:
        print(f"{n} is even")
    else:
        print(f"{n} is odd")
