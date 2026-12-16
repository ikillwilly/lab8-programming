words = ["metallica", "megadeth", "him", "radiohead", "pantera", "xandria", "rammstein"]
words.sort(key=lambda x: (len(x), x))
print(words)