word = input("Enter word: ")

sorted_word = sorted(word)

count = {}

for i in range(0, len(word)):
    if word[i] in count:
        count[word[i]] += 1
    else:
        count[word[i]] = 1

for k in count:
    print(k, "is present in the word", count[k], "times")

string = "output"