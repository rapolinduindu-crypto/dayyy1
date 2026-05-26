s = input("Enter string: ")

start = 0
max_len = 0
result = ""

for end in range(len(s)):
    for k in range(start, end):
        if s[k] == s[end]:
            start = k + 1

    if end - start + 1 > max_len:
        max_len = end - start + 1
        result = s[start:end+1]

print("Longest Substring:", result)
print("Length:", max_len)