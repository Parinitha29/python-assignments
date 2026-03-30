from collections import Counter

def bag_of_words(texts):
    all_words = ' '.join(texts).split()
    bow = Counter(all_words)
    print(bow)

bag_of_words(["hello how are you", "you are fine", "hello you"])