from Crypto.Cipher import AES

# -----------------------------
# Step 1: Load the AES key
# -----------------------------
key = bytes.fromhex("4255794d3dccfd46953146e701b7db68")  # 16 bytes key

# -----------------------------
# Step 2: Load ciphertext
# -----------------------------
with open("ciphertext.txt", "r") as f:
    hex_ciphertext = f.read().strip().replace(" ", "")
ciphertext = bytes.fromhex(hex_ciphertext)

# -----------------------------
# Step 3: Decrypt AES-128 ECB
# -----------------------------
cipher = AES.new(key, AES.MODE_ECB)

# Make sure length is multiple of 16 (AES block size)
if len(ciphertext) % 16 != 0:
    # pad with zeros (or handle differently if you know padding)
    padding_len = 16 - (len(ciphertext) % 16)
    ciphertext += bytes([0]*padding_len)

decrypted_bytes = cipher.decrypt(ciphertext)

print("Decrypted Payload (hex):")
print(decrypted_bytes.hex())

print("\nDecrypted Payload (bytes):")
print(decrypted_bytes)

# -----------------------------
# Step 4: Parse meter info
# -----------------------------
meter_id = decrypted_bytes[0:4].hex().upper()
manufacturer_code = decrypted_bytes[4:6].hex().upper()
status_byte = decrypted_bytes[6]
print(f"\nMeter ID: {meter_id}")
print(f"Manufacturer Code: {manufacturer_code}")
print(f"Status Byte: 0x{status_byte:02X}")

# -----------------------------
# Step 5: Parse Data Records
# -----------------------------
data_bytes = decrypted_bytes[7:]  # rest is data

i = 0
print("\n--- Meter Data Records ---")
while i < len(data_bytes):
    if i + 3 > len(data_bytes):
        break  # not enough bytes left for DI + length + value
    di = data_bytes[i:i+2].hex().upper()
    length = data_bytes[i+2]
    value_bytes = data_bytes[i+3:i+3+length]
    if len(value_bytes) != length:
        break  # incomplete value
    value = int.from_bytes(value_bytes, byteorder='little')
    print(f"DI: {di}, Length: {length}, Value: {value}")
    i += 3 + length
