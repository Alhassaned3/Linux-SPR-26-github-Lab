
import sys

def encode(message, shift):
    result = ""
    for char in message.upper():
        if char.isalpha():
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
    return result

shift = int(sys.argv[1])
message = ""
for line in sys.stdin:
    message += line

encoded = encode(message, shift)

# Print in blocks of 5, 10 blocks per line
i = 0
output = ""
while i < len(encoded):
    output += encoded[i:i+5] + " "
    if ((i // 5) + 1) % 10 == 0:
        output = output.rstrip() + "\n"
    i += 5

print(output.strip())
