from collections import Counter

text = """Der Algorithmus sortiert die Liste. Die Liste ist danach sortiert,
und der Algorithmus endet. Ein guter Algorithmus endet immer."""

words = text.lower().replace(".", "").replace(",", "").split() # Satzzeichen löschen

## A
word_counts = {}
for word in words:
    word_counts[word] = word_counts.get(word, 0) + 1
top3 = sorted(word_counts.items(), key=lambda paar: paar[1], reverse=True)[:3]
print("a)", top3)

## B
print("b)", Counter(words).most_common(3))

## C
by_letter = {}
for word in words:
    letter = word[0]
    if letter not in by_letter:
        by_letter[letter] = []
    if word not in by_letter[letter]:
        by_letter[letter].append(word)
print("c)", by_letter)
