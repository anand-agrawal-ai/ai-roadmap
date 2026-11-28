def jodo(a, b):
    return a + b

def ghatao(a, b):
    return a - b

def guna(a, b):
    return a * b

def bhaag(a, b):
    if b == 0:
        return "0 se bhaag nhi hota"
    return a/b

def power(a, b):
    return a ** b

print("1. Jodo 2. Ghatao  3. Guna  4. Bhaag  5.power")
choice = input("Option chuno (1-5): ")
x = float(input("Pehla number: "))
y = float(input("Doosra number: "))

if choice == "1":
    print("jawab:", jodo(x, y))
elif choice == "2":
    print("jawab:", ghatao(x, y))
elif choice == "3":
    print("jawab:", guna(x, y))
elif choice == "4":
    print("jawab:", bhaag(x, y))
elif choice == "5":
    print("jawab:", power(x, y))
else:
    print("galat option")








