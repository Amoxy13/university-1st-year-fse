import re

text = input("Введите текст: ").strip()
sentences = re.split(r'(?<=[.?!])\s+', text)

# Убираем возможные пустые элементы, если ввод был пустым
sentences = [s for s in sentences if s]

for sentence in sentences:
    print(sentence)

print(f"Предложений в тексте: {len(sentences)}")
