text = input("koi text likho: ")
words = text.lower().split()
words = [w.strip(",.!?") for w in words]

count = {}
for w in words:
    if w in count:
        count[w] += 1
    else:
        count[w] = 1

for word, n in count.items():
    print(word, "->", n)
