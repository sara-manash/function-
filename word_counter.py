def count_words(text):
    words = text.lower().split()
    say={}

    for  word in words:
        if word in say:
            say[word] += 1
        else:
            say[word] = 1

    return say
user_text = input("Enter a text: ")