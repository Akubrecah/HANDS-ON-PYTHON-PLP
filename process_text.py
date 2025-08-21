input_file = "input.txt"
output_file = "output.txt"

# Read the contents of input.txt
with open(input_file, "r", encoding="utf-8") as f:
    content = f.read()

# Count the number of words
word_count = len(content.split())

# Convert all text to uppercase
upper_content = content.upper()

# Write processed text and word count to output.txt
with open(output_file, "w", encoding="utf-8") as f:
    f.write(upper_content)
    f.write("\n\n")
    f.write(f"WORD COUNT: {word_count}\n")

print("Success: output.txt has been created with processed text and word count.")