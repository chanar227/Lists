# # MCON 141 — Lists and Strings — Quiz
#
# Complete only one format (.ipynb or .py). Use functions and previously taught Python constructs. No dictionaries, sets, comprehensions, lambda, regular expressions, recursion or new libraries. Use Pyzo or IDLE for required debugging. Submit your own work.
#
# Untimed. Estimated 30–40 minutes. Total: 100 points. Complete independently without help from another person or AI.
#
# You may stop the clock on this quiz.  This means that if you begin taking the quiz and you feel you need to study further, it is okay to put down the quiz to study.  My only request is that you wait at least 3 hours to continue the quiz.  You do not need to retake the quiz that you have started, you may edit answers should you choose to.
#
# Name: Chana Roth

# ## 1. Predict and explain — 20 points
#
# Without executing the following code, predict all three printed results. Identify the statement that mutates an existing list, the statement that creates a new list and rebinds a variable, and explain why the final lists have different lengths.

# ```python
# words = ["Moon", "Star", "Sun"]
# other = words
# other[0] = other[0].lower()
# other = other + ["Cloud"]
# print(words)
# print(other)
# print(id(words) == id(other))
# ```

# Write your predicted output and explanation here.
#
# ['moon', 'Star, 'Sun']
# ['moon', Star', 'Sun', 'Cloud']
# False
#Explanation: other[0] = other[0].lower() mutates the original list for both other and words. Only other = other + ['Cloud'] makes a new list and rebinds a variable. +cloud doesnt add it to same list it builds a new one with a other as its label, while words stay with original list. The two lists have different lengths because other points to a list with 4 items and word points to a list with 3 items, this is also why their ids are different.

# ## 2. Debug the program — 20 points
#
# The goal: For each word shorter than 4 letters, replace the word with the word "SHORT".  However, the code fails to replace words shorter than four characters. Correct it so it mutates the original list object. Use id() before and after to verify identity is preserved. Expected: ["SHORT", "moon", "SHORT", "star"].

words = ["sun", "moon", "sky", "star"]
print(id(words))

for i in range(len(words)):
    if len(words[i]) < 4:
        words[i] = "SHORT"
print(words)
print(id(words))

# Write your solution, explanation (where required), and tests here.
# original code failed because it was only reassigning word which changes the variable temporarily, it doesnt fully mutate it.

# ## 3. Extract matching words — 25 points
#
# Write a function accepting a sentence and returning words whose first and last characters are identical, ignoring capitalization. Preserve original capitalization and order. Include single-character words. Return an empty list if no matches. Expected: ["Anna", "sees", "a", "Bob"].
def extract_matching_words(sentence):
    words = sentence.split()
    matches = []
    for word in words:
        lower_word = word.lower()
        if lower_word[0] == lower_word[-1]:
            matches.append(word)
    return matches
sentence = "Anna sees a bright moon and Bob"
print(extract_matching_words(sentence))
print(extract_matching_words("Hello, how are you?"))

# Write your solution, explanation (where required), and tests here.


# ## 4. Construct a new list — 35 points
#
# Write a function accepting a list of words and a minimum length. Return a new list object containing the lengths of words whose lengths are at least the minimum, in original order. Do not mutate the original list. Return an empty list if no words qualify. For minimum 4 expect [4, 4, 6]. Verify original contents and distinct object identities. Write at least three assertions.
def get_qualifying_lengths(words, minimum):
    result = []
    for word in words:
        if len(word) >= minimum:
            result.append(len(word))
    return result

words = ["sun", "moon", "star", "sky", "planet"]
minimum = 4
lengths = get_qualifying_lengths(words, minimum)

assert lengths == [4, 4, 6]
assert words == ["sun", "moon", "star", "sky", "planet"]
assert id(words) != id(lengths)


print("Result:", lengths)
print("Original words:", words)
print("Ids:", id(words) != id(lengths))
# Write your solution, explanation (where required), and tests here.


# Academic integrity attestation: By submitting this quiz, I attest that I completed it independently, without assistance from another person or an AI tool, and in a quiet environment conducive to independent work.
#
# Type your name to attest: Chana Roth
#
# Student feedback: Approximately how much time did you spend completing this quiz? ~1 hour
