# parse_wmbus_full.py

# Decrypted payload from previous step
payload_hex = "1dfa7686542f193b1401893a869180c2b1a38c2e5da4ad8a227f1f517e0ca436cd86e14c4f788b6282f2027396fb6be327dd7d05bd1b9b0919a6cf6baa4c41ef"
data_bytes = bytes.fromhex(payload_hex)

# --- Parse Meter Info ---
meter_id = data_bytes[0:4].hex().upper()
manufacturer_code = data_bytes[4:6].hex().upper()
status_byte = data_bytes[6]
print(f"Meter ID: {meter_id}")
print(f"Manufacturer Code: {manufacturer_code}")
print(f"Status Byte: 0x{status_byte:02X}\n")

# --- Parse Main DI Records ---
index = 7
record_num = 1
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
        data = data_bytes[index:]
        index = len(data_bytes)
    else:
        data = data_bytes[index:index+length]
        index += length

    # Small values as int, larger as hex
    if length <= 4:
        value = int.from_bytes(data, byteorder='little')
        print(f"DI: {di}, Length: {length}, Value: {value}")
    else:
        print(f"DI: {di}, Length: {length}, Value (hex): {data.hex()}")

        # If DI is 3A86 (or any large nested record), parse sub-records
        if di == "3A86":
            sub_index = 0
            sub_num = 1
            print("\n--- Parsing DI 3A86 Sub-Records ---")
            while sub_index < len(data):
                # Sub DI - 2 bytes
                if sub_index + 2 > len(data):
                    break
                sub_di = data[sub_index:sub_index+2].hex().upper()
                sub_index += 2

                # Sub length - 1 byte
                if sub_index >= len(data):
                    break
                sub_length = data[sub_index]
                sub_index += 1

                # Sub data - length bytes
                if sub_index + sub_length > len(data):
                    sub_data = data[sub_index:]
                    sub_index = len(data)
                else:
                    sub_data = data[sub_index:sub_index+sub_length]
                    sub_index += sub_length

                # Convert small sub-values to int, large ones stay hex
                if sub_length <= 4:
                    sub_value = int.from_bytes(sub_data, byteorder='little')
                else:
                    sub_value = sub_data.hex()

                print(f"Record {sub_num}: DI: {sub_di}, Length: {sub_length}, Value: {sub_value}")
                sub_num += 1

    record_num += 1
