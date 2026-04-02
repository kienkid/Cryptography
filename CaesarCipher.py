def caesar_encrypt(text, shift):
    result = ""

    # Go through each character of the text in this for loop
    for i in range(len(text)):

        # Obtain the ASCII value using ord
        char_position = ord(text[i])

        # Shift factor
        new_char_position = char_position + shift

        if 97 <= char_position and char_position <= 122 and new_char_position > 122: #lowercase
                new_char_position = new_char_position - 26 
        elif 65 <= char_position and char_position <= 90 and new_char_position > 90: #uppercase
                new_char_position = new_char_position - 26

        # Convert ASCII value to character and concatenate it to final result
        result = result + chr(new_char_position)

    return result

def caesar_decrypt(cipher_text, shift):
    result = ""

    # Go through each character of the text in this for loop
    for i in range(len(cipher_text)):

        # Obtain the ASCII value using ord
        char_position = ord(cipher_text[i])

        # Shift factor
        new_char_position = char_position - shift

        if 97 <= char_position and char_position <= 122 and new_char_position < 97: #lowercase
                new_char_position = new_char_position + 26 
        elif 65 <= char_position and char_position <= 90 and new_char_position < 65: #uppercase
                new_char_position = new_char_position + 26
                
        # Convert ASCII value to character and concatenate it to final result
        result = result + chr(new_char_position)

    return result

# Argument
text = "CrytographyIsCoolzzzZZZ"
shift_factor = 2


print(f"Plain Text: {text}")
cipher_text = caesar_encrypt(text,shift_factor)
print(f"Encrypted: {cipher_text}")
print(f"Decrypted: {caesar_decrypt(cipher_text,shift_factor)}")