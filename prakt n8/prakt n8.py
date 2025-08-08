from math import factorial
from collections import Counter

word = input("Введіть слово: ").strip()
n = len(word)
freq = Counter(word)

result = factorial(n)
for count in freq.values():
    result //= factorial(count)

print("Кількість анаграм:", result)
input()  # Чтобы окно не закрывалось сразу

