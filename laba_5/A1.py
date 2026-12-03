def shorten_text(text):
    while '(' in text and ')' in text:
        left = text.rfind('(')
        right = text.find(')', left)
        if right == -1:
            break
        text = text.replace(text[left:right + 1], '')
    return ' '.join(text.split()).replace(' .', '.')

input_text = input("Исходный текст: ")
print("Укороченный текст:", shorten_text(input_text))
