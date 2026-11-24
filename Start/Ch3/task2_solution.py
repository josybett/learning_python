def find_largest(test_strings):
  maxlen = 0
  for s in test_strings:
    if len(s) > maxlen:
      maxlen = len(s)
  return maxlen

test_strings = [
    "Hello World!",
    "And how can this be? For he is the Kwisatz Haderach!",
    "Four score and seven years ago",
    "Life moves pretty fast. If you don’t stop and look around once in a while, you could miss it."
]
result = find_largest(test_strings)
print(result)