# parse_wmbus.py
# This script reads your decrypted W-MBus file and parses it

# Step 1: Read the decrypted file
with open("decrypted.hex", "rb") as f:
    data = f.read()

# Step 2: Decode UTF-16LE (removes extra 0x00 bytes)
try:
    decoded_text = data.decode('utf-16le')
except UnicodeDecodeError:
    decoded_text = data.decode('utf-8', errors='ignore')

# Step 3: Extract hex values from text
hex_values = []
for part in decoded_text.split():
    if all(c in "0123456789ABCDEFabcdef" for c in part):
        hex_values.append(part)

# Step 4: Convert hex strings to bytes
byte_array = bytes(int(h, 16) for h in hex_values)

# Step 5: Print byte array as W-MBus telegram
print("W-MBus Telegram Bytes:")
print(byte_array.hex(" ").upper())

# Optional: Save bytes to a file for further processing
with open("telegram_bytes.txt", "w") as f:
    f.write(byte_array.hex(" ").upper())

print("\nParsed telegram saved to telegram_bytes.txt")
