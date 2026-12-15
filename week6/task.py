def count_words(sentence):
    words = sentence.split()
    word_count = {}

    for word in words:
        word_count[word] = word_count.get(word, 0) + 1

    return word_count

sentence = "Python is great and Python is easy"

print(count_words(sentence))