# parse_records_readable.py

# Full decrypted payload from your W-MBus meter
data_bytes = bytes.fromhex(
    "3b1401893a869180c2b1a38c2e5da4ad8a227f1f517e0ca436cd86e14c4f788b6282f2027396fb6be327dd7d05bd1b9b0919a6cf6baa4c41ef"
)

# Meter info (already known)
meter_id = "1DFA7686"
manufacturer_code = "542F"
status_byte = 0x19

print(f"Meter ID: {meter_id}")
print(f"Manufacturer Code: {manufacturer_code}")
print(f"Status Byte: 0x{status_byte:02X}")
print("\n--- Meter Data Records ---")

# Function to parse DI records
def parse_records(data):
    i = 0
    while i < len(data):
        di = data[i:i+2].hex().upper()        # 2 bytes DI
        length = data[i+2]                    # 1 byte length
        value_bytes = data[i+3:i+3+length]    # actual data
        # Convert value to int
        if length == 1:
            value = value_bytes[0]
        else:
            value = int.from_bytes(value_bytes, byteorder='little')
        # Print human-readable or hex for large values
        if length <= 4:
            print(f"DI: {di}, Length: {length}, Value: {value}")
        else:
            print(f"DI: {di}, Length: {length}, Value (hex): {value_bytes.hex()}")
        i += 3 + length

# Call function
parse_records(data_bytes)
