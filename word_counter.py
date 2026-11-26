from unittest import result


def count_words(text):
    words = text.lower().split()
    say={}

    for  word in words:
        if word in say:
            say[word] += 1
        else:
            say[word] = 1

    return say
text = input("Enter a text: ")
print(count_words(text))
print(result)

encoxsoz = ""
encoxsay = 0
for word, count in result.items():
    if count > encoxsay:
        encoxsoz = word
        encoxsay = count

print("en cox soz :", encoxsoz)