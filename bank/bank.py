message = input("Greeting: ").lower().strip()
if message[0:5] == 'hello':
    print("$0")
elif message[0] == 'h':
    print("$20")
else:
    print("$100")
