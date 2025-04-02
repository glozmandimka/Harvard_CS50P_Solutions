text = input("Enter: ").lower()


def is_valid(s: str) -> bool:
    if '42' in s or 'forty-two' in s or 'forty two' in s:
        return True
    else:
        return False

if is_valid(text):
    print("Yes")
else:
    print("No")
