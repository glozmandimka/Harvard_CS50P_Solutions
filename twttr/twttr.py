def valid(s: str) -> str:
    for i in s:
        if i.upper() in ['A', 'E', 'I', 'O', 'U']:
            s = s.replace(i, '')
    return s


text = input("Input: ")
print(f"Output: {valid(text)}")
