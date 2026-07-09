# 7-9-26
# runtime complexity is O(n) --> linear
#   used dictionaries for constant runtime and the for loop is linear
#   following operations are also constant

import sys
import string

# alphabet dictionary ('a':0,...)
alph = {letter: i for i, letter in enumerate(string.ascii_lowercase)}
whitespace = set(string.whitespace)
punctuation = set(string.punctuation)
revAlph = {v: k for k, v in alph.items()}

# provides the correct formatting for the user
print("\nUsage: python vigenere_cipher.py (-e|-d) <text> <key>")

# checks if requirement arguments given, if not, the program ends
if len(sys.argv) < 4:
    print("Make sure the formatting is correct.\n")
    sys.exit()
text = sys.argv[-2]
key = sys.argv[-1]


def encrypt(plainText:str, key:str, input:list):
    tempStr = []
    j = 0
    # goes through each provided character
    # calculations based on j (index if non-alphabet char excluded), not i (index of character)
    # replaces uppercase and non-alphabet characters as provided
    for i in range(len(plainText)):
        if plainText[i] in alph:
            tempStr.append(revAlph.get((alph[plainText[i]] + alph[key[(j % len(key))].lower()]) % 26))
            j += 1
        elif plainText[i].isupper():
            tempStr.append(revAlph.get((alph[plainText[i].lower()] + alph[key[(j % len(key))].lower()]) % 26).upper())
            j += 1
        else: tempStr.append(plainText[i])
            
    return ''.join(tempStr)


def decrypt(ciphText:str, key:str, input:list) -> str:
    tempStr = []
    j = 0
    for i in range(len(ciphText)):
        if ciphText[i] in alph:
            tempStr.append(revAlph.get((alph[ciphText[i]] - alph[key[(j % len(key))].lower()]) % 26))
            j += 1
        elif ciphText[i].isupper():
            tempStr.append(revAlph.get((alph[ciphText[i].lower()] - alph[key[(j % len(key))].lower()]) % 26).upper())
            j += 1
        else: tempStr.append(ciphText[i])
            
    return ''.join(tempStr)


def main():
    # checks for flag (decrypt or encrypt), printing the key and the desired result
    # makes sure the required arguments are present
    if len(sys.argv) >= 4:
        if "-e" in sys.argv:
            print(f"Given key: {key}\t{encrypt(text, key, sys.argv)}")
        elif "-d" in sys.argv:
            print(f"Given key: {key}\t{decrypt(text, key, sys.argv)}")

if __name__ == "__main__":
    main()
