par = "Lorem ipsum dolor sit amet consectetur adipiscing elit Curabitur eget bibendum turpis Curabitur scelerisque eros ultricies venenatis mi at tempor nisl Integer tincidunt accumsan cursus"

counts = {}

# Your code here
for letter in par:
    letter_lower= letter.lower()
    if letter_lower.isalpha():
        if letter_lower in counts:
            counts[letter_lower] += 1
        else:
            counts[letter_lower] = 1

print(counts)
