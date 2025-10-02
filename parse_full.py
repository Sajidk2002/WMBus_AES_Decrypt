# parse_full.py - Full Meter + Sub-record Parser

# -------------------------------
# Step 1: Decrypted payload from earlier
# -------------------------------
payload_hex = (
    "1dfa7686542f193b1401893a869180c2b1a38c2e5da4ad8a227f1f517e0ca436cd86e14c4f788b6282f2027396fb6be327dd7d05bd1b9b0919a6cf6baa4c41ef"
)
data_bytes = bytes.fromhex(payload_hex)

# -------------------------------
# Step 2: Extract Meter Info
# -------------------------------
meter_id = data_bytes[0:4].hex().upper()
manufacturer_code = data_bytes[4:6].hex().upper()
status_byte = data_bytes[6]

print(f"Meter ID: {meter_id}")
print(f"Manufacturer Code: {manufacturer_code}")
print(f"Status Byte: 0x{status_byte:02X}\n")

# -------------------------------
# Step 3: Parse Main DI Records
# -------------------------------
index = 7
record_num = 1
main_records = []

print("--- Meter Data Records ---")
while index < len(data_bytes):
    # DI - 2 bytes
    if index + 2 > len(data_bytes):
        break
    di = data_bytes[index:index+2].hex().upper()
    index += 2

    # Length - 1 byte
    if index >= len(data_bytes):
        break
    length = data_bytes[index]
    index += 1

    # Data - length bytes
    if index + length > len(data_bytes):
        value_bytes = data_bytes[index:]
        index = len(data_bytes)
    else:
        value_bytes = data_bytes[index:index+length]
        index += length

    # Save record
    main_records.append((di, length, value_bytes))

    # Show value
    if length <= 4:
        value = int.from_bytes(value_bytes, byteorder='little')
        print(f"DI: {di}, Length: {length}, Value: {value}")
    else:
        print(f"DI: {di}, Length: {length}, Value (hex): {value_bytes.hex()}")

# -------------------------------
# Step 4: Parse Sub-records for DI 3A86
# -------------------------------
for record in main_records:
    di, length, value_bytes = record
    if di == "3A86":
        print("\n--- Parsing DI 3A86 Sub-Records ---")
        sub_index = 0
        sub_num = 1
        while sub_index < len(value_bytes):
            # Sub DI - 2 bytes
            if sub_index + 2 > len(value_bytes):
                break
            sub_di = value_bytes[sub_index:sub_index+2].hex().upper()
            sub_index += 2

            # Sub Length - 1 byte
            if sub_index >= len(value_bytes):
                break
            sub_length = value_bytes[sub_index]
            sub_index += 1

            # Sub Data - length bytes
            if sub_index + sub_length > len(value_bytes):
                sub_data = value_bytes[sub_index:]
                sub_index = len(value_bytes)
            else:
                sub_data = value_bytes[sub_index:sub_index+sub_length]
                sub_index += sub_length

            # Convert small lengths to int, else keep hex
            if sub_length <= 4:
                sub_value = int.from_bytes(sub_data, byteorder='little')
            else:
                sub_value = sub_data.hex()

            print(f"Record {sub_num}: DI: {sub_di}, Length: {sub_length}, Value: {sub_value}")
            sub_num += 1
