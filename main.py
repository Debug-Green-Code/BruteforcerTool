import time as t

password = 123


def crack():
    for i in range(1000):
        print(f"[+] Trying {i}")
        t.sleep(0.01)

        if i == password:
            print(f"password found >> {i}")
            return

    print("password not found.")


print("=========================================")
print("FexCrack v1 | Password Cracking Test tool")
print("=========================================")
print("this is just a password cracking test tool to learn brute-forcing")
val = input("Start? (y/n) >> ")

if val == "y":
    crack()
else:
    print("okay")

