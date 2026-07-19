# MINI PROJECT 5
# String Analyser

text = input("enter your text: ")
alpha_count = 0
vowel_count = 0
consonant_count = 0
uppercase_count = 0
lowercase_count = 0
digit_count = 0
odd_count = 0
even_count = 0
space_count = 0
specialch_count = 0
for ch in text:
    if ch.isalpha():
        alpha_count += 1
        if ch.lower() in "aeiou":
            vowel_count += 1
        else:
            consonant_count += 1
    elif  ch.isdigit():
            digit_count += 1
            if int(ch) % 2 == 0:
                even_count += 1 
            else:
                odd_count += 1
    elif ch == " ":
        space_count += 1
    else:
        specialch_count += 1
    
    if ch.isupper():
        uppercase_count += 1
    if ch.islower():
        lowercase_count += 1
rev = text[::-1]
if rev.lower() == text.lower():
    palindrome_status = "yes"
else:
    palindrome_status = "not"


if alpha_count <= 0 and digit_count <= 0 :
    c = "comparable characters not found"
elif alpha_count == digit_count:
    c = "alphabets and digits are equal"
elif alpha_count > digit_count:
    c = "maximum alphabets"
else:
    c = "maximum digits"


if uppercase_count <= 0 and lowercase_count <= 0:
    s = "no alphabetic letters found"
elif uppercase_count == lowercase_count:
    s = "uppercase latters and lowercase letters both are equal"
elif uppercase_count > lowercase_count:
    s = "maximum uppercase letters"
else:
    s = "maximum lowercase letters"



print("______________________TEXT ANALYSIS REPORT_________________________")
print()
print("Basic Report")
print("total characters: ",len(text))
print("characters without spaces: ",len(text) - space_count)
print()
print("Alphabet Analysis")
print("total alphabets: ",alpha_count)
print("uppercase letters: ",uppercase_count)
print("lowercase letters: ",lowercase_count)
print("total vowels: ",vowel_count)
print("total consonants: ",consonant_count)
print()
print("Number Analysis")
print("total digits: ",digit_count)
print("even digits: ",even_count)
print("odd digits: ",odd_count)
print()
print("Symbol Analysis")
print("total special characters: ",specialch_count)
print("total spaces: ",space_count)
print()
print("Palindrome Check")
print("Palindrome: ",palindrome_status)
print("Reverse text: ",rev)
print()
print("Comparison Analysis")
print("alphabet vs digit: ",c)
print("uppercase vs lowercase: ",s)