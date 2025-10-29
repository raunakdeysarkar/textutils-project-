from textutils.reverse import reverse_text
from textutils.palindrome import is_palindrome
from textutils.wordcount import count_words

# Sample text input
text = "madam is walking to the park"

print("Original Text:", text)
print("Reversed Text:", reverse_text(text))
print("Word Count:", count_words(text))
print("Is Palindrome?:", is_palindrome("madam"))
