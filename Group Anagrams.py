from collections import defaultdict
words = ["eat", "tea", "tan", "ate", "nat", "bat"]
# Output: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]

anagrams=defaultdict(list)

for word in words:
    key=tuple(sorted(word))
    anagrams[key].append(word)

print(list(anagrams.values()))
