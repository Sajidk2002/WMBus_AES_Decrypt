# Full payload from decryption (bytes)
data_bytes = bytes.fromhex(
    "3b1401893a869180c2b1a38c2e5da4ad8a227f1f517e0ca436cd86e14c4f788b6282f2027396fb6be327dd7d05bd1b9b0919a6cf6baa4c41ef"
)

index = 0
while index < len(data_bytes):
    if index + 3 > len(data_bytes):
        break  # prevent overflow

    di = data_bytes[index:index+2].hex().upper()
    length = data_bytes[index+2]
    value_bytes = data_bytes[index+3:index+3+length]

    if len(value_bytes) < length:
        break  # safety check

    value = int.from_bytes(value_bytes, byteorder='little')
    print(f"DI: {di}, Length: {length}, Value: {value}")

    index += 2 + 1 + length  # move to next record
