def sayHello(name="world"):
    print(f"hello, {name}")

def main():
    sayHello(input("Name: "))

if __name__ == "__main__":
    main()