# parse_records.py

# Decrypted payload (hex)
decrypted_payload_hex = "1dfa7686542f193b1401893a869180c2b1a38c2e5da4ad8a227f1f517e0ca436cd86e14c4f788b6282f2027396fb6be327dd7d05bd1b9b0919a6cf6baa4c41ef"

# Convert to bytes
data_bytes = bytes.fromhex(decrypted_payload_hex)

# Extract Meter info (first 7 bytes)
meter_id = data_bytes[0:4].hex().upper()
manufacturer_code = data_bytes[4:6].hex().upper()
status_byte = data_bytes[6]

print(f"Meter ID: {meter_id}")
print(f"Manufacturer Code: {manufacturer_code}")
print(f"Status Byte: 0x{status_byte:02X}\n")

# Remaining bytes are the actual meter records
record_bytes = data_bytes[7:]

print("--- Meter Data Records ---")

index = 0
while index < len(record_bytes):
    if index + 2 > len(record_bytes):
        break  # incomplete record
    
    di_bytes = record_bytes[index:index+2]
    di = di_bytes.hex().upper()
    index += 2
    
    length = record_bytes[index]
    index += 1
    
    value_bytes = record_bytes[index:index+length]
    index += length
    
    # Determine how to display value
    if length <= 4:
        # Convert small values to integer (little endian)
        value = int.from_bytes(value_bytes, byteorder='little')
        print(f"DI: {di}, Length: {length}, Value: {value}")
    else:
        # Show as hex for larger/multi-byte values
        print(f"DI: {di}, Length: {length}, Value (hex): {value_bytes.hex()}")
