@staticmethod
def getchar() -> int:
    s = input()
    return ord(s[0]) if s else 0

@staticmethod
def putchar(c: int):
    print(chr(c), end='')