from string import ascii_letters, digits

chars = ascii_letters + digits

for i in chars:
    for j in chars:
        for k in chars:
            for l in chars:
                print(i + j + k + l)
