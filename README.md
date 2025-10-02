# W-MBus AES-128 Telegram Decryption

## Overview
This project decrypts AES-128 encrypted W-MBus telegrams according to OMS Volume 2 standard.

## Input
- Encrypted telegram: `data/ciphertext.txt`
- AES-128 key (hex): `data/key.txt`

## Output
- Decrypted payload displayed in hex format
- Parsed Meter Data Records

## How to Run
1. Open `src/main.cpp` in your C++ IDE (VS Code, Keil, etc.)  
2. Include AES library files (`aes.cpp`, `aes.h`)  
3. Compile and run  

## Sample Output
Meter ID: 1DFA7686
Manufacturer Code: 542F
Status Byte: 0x19
DI: 3B14, Length: 1, Value: 137
DI: 3A86, Length: 145, Value (hex): 80c2b1a38c2...

## Reference
- OMS Volume 2 specification: [OMS Spec](https://oms-group.org/wp-content/uploads/2024/10/OMS-Spec_Vol2_Primary_v501_01.pdf)
