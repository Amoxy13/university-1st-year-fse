def remove_parentheses(text):
    while '(' in text and ')' in text:
        left = text.rfind('(')
        right = text.find(')', left)
        if right == -1:
            break
        text = text.replace(text[left:right + 1], '')
    return text

source_text = input("Исходный текст: ")
result_text = remove_parentheses(source_text)
print("Укороченный текст:", result_text)
