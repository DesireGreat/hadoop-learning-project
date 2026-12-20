# sentence = "Natural Language Processing Is Very Useful"

# print("Original Sentence:")
# print(sentence)

# lowercase_sentence = sentence.lower()

# print("\nSentence in Lowercase:")
# print(lowercase_sentence)

# word_tokens = lowercase_sentence.split()

# print("\nWord Tokens:")
# print(word_tokens)

# print("\nTotal Number of Tokens:")
# print(len(word_tokens))



import re

text = "The STUDENTS are playing happily!!!"

# Cleaning
cleaned = re.sub(r'[^a-zA-Z\s]', '', text.lower())
print("Cleaned Text:", cleaned)

# Tokenization
tokens = cleaned.split()
print("Tokens:", tokens)

# Lemmatization
lemmas = {
    "students": "student",
    "are": "be",
    "playing": "play"
}

result = [lemmas.get(word, word) for word in tokens]
print("Lemmatized Words:", result)