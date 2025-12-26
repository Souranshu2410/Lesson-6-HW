def remove_duplicate(str1):
    words = str1.split()
    result = []

    for word in words:
        if word not in result:
            result.append(word)
    
    return " ".join(result)


str1 = "hi hi how are you"
print(remove_duplicate(str1))