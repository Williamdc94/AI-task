def checkfruit(gram, texture):
    if texture > 0.6:
        return "Orange"
    else:
        return "Apple"

print(checkfruit(100, 0.1))
print(checkfruit(100, 0.9))