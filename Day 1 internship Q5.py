text = input("Enter a string: ")
output = ""

for i in range(len(text)):
    duplicate = False

    for j in range(len(output)):
        if text[i] == output[j]:
            duplicate = True
            break

    if not duplicate:
        output += text[i]

print("After Removing Duplicates:", output)