def tous_differents(nombres):
    vus = []
    for n in nombres:
        if n in vus:
            return False
        vus.append(n)
    return True


print(tous_differents([1, 5, 7, 9]))
print(tous_differents([2, 4, 5, 5, 7, 9]))