from collections import Counter

def most_frequent_word(text):
    words = text.split()
    freq = Counter(words)
    word, count = freq.most_common(1)[0]
    print(f"{word} -> {count}")

most_frequent_word("hello how are you i am fine thank you")