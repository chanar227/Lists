# %%
# # MCON 141 — Lists and Strings — Homework
#
# Complete only one format (.ipynb or .py). Use functions and previously taught Python constructs. No dictionaries, sets, comprehensions, lambda, regular expressions, recursion or new libraries. Use Pyzo or IDLE for required debugging. Submit your own work.
#
# Target: 120 minutes. Total: 100 points.
#
# Name: Chana Roth

# %%
# ## 1. The Guest List — 10 points / 10 min
#
# Write a function returning a new list of names with leading/trailing spaces removed and lowercase letters. Preserve order and duplicates; do not mutate the original. Print both lists and verify distinct identities using id(). Expected: ["sarah", "rachel", "leah", "rachel", "sarah", "esther"].

def new_list(guest_list):
    cleaned = []
    for name in guest_list:
        cleaned.append(name.strip().lower())
    return cleaned

guests = ["  SARAH ", "Rachel", " leah ", "RACHEL ", " Sarah", "Esther"]
result = new_list(guests)
print(f"Original Guest List: {guests}")
print(f"New guest list: {result}")
print(f"Original ID: {id(guests)}")
print(f"Cleaned ID: {id(result)}")

# Write your solution, explanation (where required), and tests here.

# %%
# ## 2. The Hidden Message — 15 points / 15 min
#\pl
# Write a function returning an uppercase string made from the first character of each nonempty word. Ignore empty strings; do not mutate the original list. Expected: BELIEVE. Test at least three lists including an empty list.

def hidden_message(word_list):
    message = ""
    for word in word_list:
        if word != "":
            message += word[0].upper()
    return message

words = ["bright", "eagle", "lantern", "island", "evening", "valley", "emerald"]
print(hidden_message(words))
print(hidden_message(["Harry","", "Eli", "lilly", "Lucy", "Ollie"])) #prints HELLO
print(hidden_message([]))

# Write your solution, explanation (where required), and tests here.

# %%
# ## 3. The Search Engine — 15 points / 20 min
#
# Write a function accepting titles and a search term. Return a new list of titles containing the term, case-insensitively. Preserve original capitalization and order; do not mutate the original. Return an empty list if no matches. Test multiple, one and zero matches. For GARDEN expect The Secret Garden, A Garden of Stars, The Midnight Garden.

def search_titles(title_list, search_term):
    matches = []
    target = search_term.lower()
    for title in title_list:
        if target in title.lower():
            matches.append(title)
    return matches

titles = ["The Secret Garden", "Python Programming", "A Garden of Stars", "Learning Python", "The Midnight Garden"]
term = "GARDEN"

print(f"Multiple matches: {search_titles(titles, term)}")
print(f"One match: {search_titles(titles, "learning")} ")
print(f"Zero matches: {search_titles(titles, "history")}")

# Write your solution, explanation (where required), and tests here.

# %%
# ## 4. The Vocabulary Investigator — 20 points / 25 min
#
# Write a function accepting a sentence and returning lowercase words appearing exactly once, in original order. Compare case-insensitively; spaces separate words. Exclude all occurrences of repeated words. No dictionaries or sets. Expected: ["hope", "and", "joy"]. Test all unique, all repeated, mixed capitalization and empty string.

def unique_vocab(text):
    lower_words = text.lower().split()
    unique_words = []
    for word in lower_words:
        if lower_words.count(word) ==1:
            unique_words.append(word)
    return unique_words

sentence = "Hope brings light and light brings joy"
print("Standard:", unique_vocab(sentence))
print("All Unique:", unique_vocab("Red yellow green"))
print("All repeated:", unique_vocab("hi Hi HI"))
print("Empty String:", unique_vocab(""))
# Write your solution, explanation (where required), and tests here.

# %%
# ## 5. The Mysterious Guest List — 15 points / 20 min
#
# The code should return cleaned names without mutating the original. Debug in Pyzo or IDLE: set a breakpoint inside the function, step through, observe both lists and their IDs, identify the responsible statement, explain the unexpected mutation, repair it, and write assertions verifying contents and distinct identities. Include a brief debugging explanation.

def clean_guests(guests):
    cleaned = []
    for name in guests:
        cleaned.append(name.strip(),lower())
    return cleaned

original = ["  SARAH", "Rachel  ", " LEAH "]
result = clean_guests(original)
print(original)
print(result)
print(id(original))
print(id(result))

assert original == [" SARAH", "Rachel ", " LEAH "]
assert result == ["sarah", "rachel", "leah"]
assert id(original) != id(result)

# Write your solution, explanation (where required), and tests here.
#The bug was found in cleaned = guests. In python lists are mutable, assigning cleaned = guests doesnt create a new list, just two variables with the same id. Correct way to write it is cleaned = [], a new empty list, and use .append() to add the names. Then add assertions to verify everything worked.
# %%
# ## 6. The Word Pattern Investigator — 25 points / 30 min
#
# A palindrome reads the same forward and backward. Write a function returning a new list of palindromes, comparing case-insensitively while preserving original capitalization and order. Ignore empty strings; do not mutate the original. Construct the reversed word using a loop and string operations; no reversed() or reverse slicing. Expected: ["level", "radar", "civic", "Anna"]. Test odd/even lengths, single characters, empty strings, no matches and empty list.
def find_palindromes(word_list):
    palindromes = []
    for word in word_list:
        if word != "":
            lower_word = word.lower()
            reverse = ""
            for char in lower_word:
                reverse = char + reverse
            if lower_word == reverse:
                palindromes.append(word)
    return palindromes

words = ["level", "garden", "radar", "python", "civic", "Anna", "moon"]
print("Standard:", find_palindromes(words))
print("Odd/Even and single characters:", find_palindromes(["a", "bb", "noon", "xyz"]))
print("empty strings:", find_palindromes(["", "hannah", ""]))
print("No matches:", find_palindromes(["hello", "goodbye"]))
print("Empty List:", find_palindromes([]))
# Write your solution, explanation (where required), and tests here.

