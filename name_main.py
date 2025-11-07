print(__name__)
def Hello(name):
    return f"This is {name}"
n=input("Enter your name:")


if __name__=="__main__":
    print(Hello(n))