def is_palindrome(teststr):
    temp = teststr.lower()
    newsrt = ""
    for char in temp:
        if char.isalnum():
            newsrt += char

    reversedstr = ""
    strindx = len(newsrt) - 1
    while strindx >= 0:
        reversedstr += newsrt[strindx]
        strindx -= 1
    return newsrt == reversedstr


test_word = 'Radar'
print(is_palindrome(test_word))
test_word = 'hello'
print(is_palindrome(test_word))