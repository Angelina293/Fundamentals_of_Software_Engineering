import re

text = input("Введите текст: ")
sentences = re.split(r'(?<=[.?!])\s+', text.strip())

for s in sentences:
    print(s)

print("Предложений в тексте:", len(sentences))
