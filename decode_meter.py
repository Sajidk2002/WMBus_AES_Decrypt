# decode_meter.py

data_bytes = bytes.fromhex(
    "6D30FC343606902537CA231FA2DA5889BE8DF3673EC136AEBFB80D4CE395BA98F6B3844A115E4BE1B1C9F0A2D5FFBB92906AA388DEAA82C929310E9E5C4C0922A784DF89CF0DED833BE8DA996EB5885409B6C9867978DEA24001D68C603408D758A1E2B91C42EBAD86A9B9D287880083BB0702850574D7B51E9C209ED68E0374E9B01FEBFD92B4CB9410FDEAF7FB526B742DC9A8D068"
)

# Example: Parse first few fields (Meter ID, Manufacturer, Status)
meter_id = data_bytes[0:4]          # Usually first 4 bytes
manufacturer = data_bytes[4:6]      # Next 2 bytes
status = data_bytes[6]               # Next byte

print("Meter ID:", meter_id.hex().upper())
print("Manufacturer Code:", manufacturer.hex().upper())
print("Status Byte:", hex(status))

# Optional: Print full decoded data in readable format
print("\nFull Data Bytes:")
for i, b in enumerate(data_bytes):
    print(f"Byte {i:03}: {b:02X}")
