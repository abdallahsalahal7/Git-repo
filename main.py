def sayHello(name):
    print(f"hello, {name}")
def checkName(name):
    if not name:
        return "world"
    return name

def main():
    name = input("Name: ")
    name = checkName(name)
    sayHello(name)

if __name__ == "__main__":
    main()
