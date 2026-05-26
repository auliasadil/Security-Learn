def text_to_xml_hex_entities(text):
    encoded_chars = []
    for char in text:
        # Get the Unicode code point of the character
        code_point = ord(char)
        # Format it as a hexadecimal XML entity
        encoded_chars.append(f"&#x{code_point:02x};")
    return "".join(encoded_chars)

# Example: Encoding standard alphanumeric text
plain_text = "1 OR 1=1 --"
encoded_text = text_to_xml_hex_entities(plain_text)

print(f"Original: {plain_text}")
print(f"Encoded : {encoded_text}")
