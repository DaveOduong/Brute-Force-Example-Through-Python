from itertools import product
from string import ascii_letters, digits, punctuation

length = int(input("Enter character length: "))
all_chars = ascii_letters + digits + punctuation

for count, combo in enumerate(product(all_chars, repeat=length), 1):
    element = "".join(combo)
    
    # Print only every 10,000th item to keep output size minimal
    if count % 10000 == 0:
        print(f"Generated {count} items... Latest: {element}")
print("Finished writing all possible combinations")
