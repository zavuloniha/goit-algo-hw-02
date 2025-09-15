from collections import deque

line = "this is the test line for home work"

def is_pal(s: str) :
    text = ''.join(ch.lower() for ch in s if not ch.isspace())
    dq = deque(text) 
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return print("Рядок не є паліндромом")
    return print("Рядок є паліндромом")


is_pal(line)
is_pal("abba")
is_pal("А  роза упала на лапу Азора")
is_pal("abcba")
is_pal("Привіт")