# parse_wmbus_bytes.py
# This reads the raw decrypted file and prints ASCII-readable parts

# 1. Read raw decrypted bytes
with open("decrypted.hex", "rb") as f:
    data = f.read()

# 2. Print full byte values (decimal and hex)
print("Byte values (decimal):")
print(list(data))

print("\nByte values (hex):")
print([hex(b) for b in data])

# 3. Convert to readable ASCII where possible
ascii_text = ''.join([chr(b) if 32 <= b <= 126 else '.' for b in data])
print("\nASCII Output:")
print(ascii_text)

# 4. Save ASCII to file
with open("ascii_output.txt", "w", encoding="utf-8") as f:
    f.write(ascii_text)

print("\nASCII output saved to ascii_output.txt")
