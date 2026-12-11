
def filter_strings(words, k):
    result = []

    for word in words:
        if len(word) > k:
            result.append(word)

    return result

words = ["apple", "pie", "banana"]
k = 3
print(filter_strings(words, k))
