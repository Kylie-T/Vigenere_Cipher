# Vigenère cipher

A Python program that encrypts and decrypts messages using the Vigenère cipher, a classical encryption method that shifts letters based on a repeating keyword.

## Features
- Encrypt and decrypt text using a custom key
- Preserve uppercase and lowercase letters
- Preserves spaces, numbers, and special characters
- Run directly from the command line
- Linear time complexity - O(n)

## Usage
Requires Python 3. No external libraries are needed

### Encryption
```bash
python vig_ciph.py -e "Hello, World!" "KEY"
```

Encrypted message: `Rijvs, Uyvjn!`

### Decryption
```bash
python vig_ciph.py -d "Rijvs, Uyvjn!" "KEY"
```

Decrypted message: `Hello, World!`

## How It Works
Each letter in the message is shifted by a different amount depending on the corresponding letter in the key. The key repeats until the entire message has been processed.

Dictionaries are used to map letters to numberical values, and modular arithmetic is used to wrap around the alphabet.

Spaces, numbers, and punctuation remain unchanged and do not affect the position of the key.

## Concepts Used
- Python
- Cryptography
- Modular arithmetic
- Dictionaries
- Command-line arguments
- Time complexity
