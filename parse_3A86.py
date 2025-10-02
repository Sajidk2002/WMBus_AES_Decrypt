# parse_3A86.py - FULL sub-record parser
payload_hex = "80c2b1a38c2e5da4ad8a227f1f517e0ca436cd86e14c4f788b6282f2027396fb6be327dd7d05bd1b9b0919a6cf6baa4c41ef"
data_bytes = bytes.fromhex(payload_hex)

index = 0
record_num = 1

print("\n--- Parsing DI 3A86 Sub-Records ---")
while index < len(data_bytes):
    # DI - 2 bytes
    if index + 2 > len(data_bytes):
        break
    sub_di = data_bytes[index:index+2].hex().upper()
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

    # Value - small lengths as int, larger as hex
    if length <= 4:
        value = int.from_bytes(data, byteorder='little')
    else:
        value = data.hex()

    print(f"Record {record_num}: DI: {sub_di}, Length: {length}, Value: {value}")
    record_num += 1
