from string import ascii_letters, digits, punctuation

# Combine all character sets into one string
all_chars = ascii_letters + digits + punctuation

for i in all_chars:
    for j in all_chars:
        for k in all_chars:
            for l in all_chars:
                print(i + j + k + l)
