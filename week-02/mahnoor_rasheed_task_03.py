# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 03: Loops (Session 03)
# ============================================================
#
#  Name            : Mahnoor Rasheed
#  GitHub username : mahnoorrasheed786
#  GitHub Profile  : https://github.com/mahnoorrasheed786
#  LinkedIn        : https://www.linkedin.com/in/mahnoorrasheed52786/
#  Date            : 27 November 2026
#
#  (File name: mahnoor_rasheed_task_03.py)
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------

# 1) My prediction: Hi 0 / Hi 1 / Hi 2 (each on its own line)
print("--- Ex1 (1) ---")
for i in range(3):
    print("Hi", i)

# 2) My prediction: 12 (i = 1, 2, 3 -> 2 + 4 + 6)
print("--- Ex1 (2) ---")
x = 0
for i in range(1, 4):
    x += i * 2
print(x)

# 3) My prediction: 321 (end="" keeps it on one line)
print("--- Ex1 (3) ---")
for i in range(3, 0, -1):
    print(i, end="")
print()

# 4) My prediction: co (the loop stops when it reaches "d")
print("--- Ex1 (4) ---")
for ch in "code":
    if ch == "d":
        break
    print(ch, end="")
print()

# 5) My prediction: 1 2 4 5 (0 and 3 are skipped by continue)
print("--- Ex1 (5) ---")
for i in range(6):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()

# 6) My prediction: 2 5 8 (start at 2, step 3, stop before 10)
print("--- Ex1 (6) ---")
for i in range(2, 10, 3):
    print(i, end=" ")
print()


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------

print("--- Ex2 fixed program ---")

count = 1
while count <= 5:
    print(count)
    count += 1

total = 0
for i in range(1, 6):
    total += i

print("Sum of 1 to 5:", total)


# ------------------------------------------------------------
# Exercise 3: Number guessing game
# ------------------------------------------------------------

import random

secret = random.randint(1, 10)
tries = 0

while True:
    guess = int(input("Guess (1-10): "))
    tries += 1

    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct! You took", tries, "tries")
        break


# ############################################################
#  PART B: TASKS
# ############################################################


# ------------------------------------------------------------
# Task 1: Multiplication table
# ------------------------------------------------------------

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------

# 1) My prediction: 1 4 9
print("--- Task2 (1) ---")
for i in range(1, 4):
    print(i * i, end=" ")
print()

# 2) My prediction: 18
print("--- Task2 (2) ---")
total = 0
for i in range(0, 10, 3):
    total += i
print(total)

# 3) My prediction: 3 / 2 / 1 (each on its own line)
print("--- Task2 (3) ---")
n = 3
while n > 0:
    print(n)
    n -= 1

# 4) My prediction: lp (both "o" letters are skipped by continue)
print("--- Task2 (4) ---")
for ch in "loop":
    if ch == "o":
        continue
    print(ch, end="")
print()

# 5) My prediction: 10
print("--- Task2 (5) ---")
count = 0
for i in range(5):
    for j in range(2):
        count += 1
print(count)

# 6) My prediction: 5 3 1
print("--- Task2 (6) ---")
for i in range(5, 0, -2):
    print(i, end=" ")
print()


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------

print("--- Task3 fixed program ---")

total = 0

for i in range(1, 11):
    if i % 2 == 0:
        total += i

print("Sum of even numbers 1-10:", total)

count = 10

while count > 0:
    print(count)
    count -= 1


# ------------------------------------------------------------
# Task 4: Character counter
# ------------------------------------------------------------

sentence = input("Sentence: ")

vowels = 0
digits = 0
spaces = 0

for ch in sentence.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1

print("Vowels:", vowels)
print("Digits:", digits)
print("Spaces:", spaces)


# ------------------------------------------------------------
# Task 5: Your field (Option A: GC content)
# ------------------------------------------------------------

sequence = input("Enter a DNA sequence: ").upper()

gc_count = 0

for base in sequence:
    if base == "G" or base == "C":
        gc_count += 1

if len(sequence) > 0:
    gc_content = gc_count / len(sequence) * 100
    print(f"GC content: {gc_content:.1f}%")
else:
    print("You did not enter a sequence.")