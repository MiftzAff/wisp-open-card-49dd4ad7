s="wisp open golf"
print("".join(chr(97+(ord(c)-94)%26)if c.isalpha()else c for c in s))
