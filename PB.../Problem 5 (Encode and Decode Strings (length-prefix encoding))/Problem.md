# Array and Hashing
Premium
Encode and Decode Strings (length-prefix encoding)

Problem: turn a list of strings into one string, then decode it back. Strings may contain any character, so a plain separator like , is unsafe.

Pattern: write the length of each string, then a delimiter, then the string. When decoding, read the length first, then jump exactly that many characters. This works even if the string itself contains
