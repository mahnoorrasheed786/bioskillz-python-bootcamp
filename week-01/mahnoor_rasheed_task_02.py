# ==============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  Task 02: Strings & Conditional Statements
# ==============================================================

#  Name            : Mahnoor Rasheed
#  GitHub username : mahnoorrasheed786
#  GitHub Profile  : https://github.com/mahnoorrasheed786
#  LinkedIn        : https://www.linkedin.com/in/mahnoorrasheed52786/
#  Date            : 28 November 2026

#  (File name: mahnoor_rasheed_task_02.py)
#  Deadline : Friday, 20 November 2026, 9:00 PM (PKT)
#  Submit   : Upload this file to YOUR OWN GitHub repository.

#  Empowering Skills | Lead with Science


# ==============================================================
# PART A: SESSION EXERCISES
# ==============================================================

# The exercise questions are in the Session 02 recording.
# Watch the video, note down Exercises 1, 2 and 3, and solve
# them here.

# Session 02 recording (YouTube playlist):
# https://youtube.com/playlist?list=PLOMPeCDSq-kc&si=uY9I27bFj8yUqc00


# --------------------------------------------------------------
# Exercise 1
# --------------------------------------------------------------

print("Python"[1:4])  # Output: yth

print("Banana".count("an"))  # Output: 2

print("Hello"[-1])  # Output: o

print("Zebra" > "Apple")  # Output: True, compares strings character by character

print(5 > 3 and 2 > 4)  # Output: False, both conditions must be True

print(not "")  # Output: True, not reverses the Boolean value


# --------------------------------------------------------------
# Exercise 2
# --------------------------------------------------------------

marks = int(input("Marks: "))

if marks >= 50:
    print("Pass")
else:
    print("Fail")

answer = input("Again? ")

if answer == "yes":
    print("Restarting...")


# --------------------------------------------------------------
# Exercise 3
# --------------------------------------------------------------

stuName = input("Please Enter your name: ").strip().title()
stuMarks_str = input("Please enter your marks (0-100): ")

# Check whether the input contains digits
if not stuMarks_str.isdigit():
    print("Error: Please input a valid value (0-100).")

else:
    stuMarks = int(stuMarks_str)

    print(f"Student name: {stuName}")
    print(f"Marks (0-100): {stuMarks}")

    if stuMarks > 100 or stuMarks < 0:
        print("Marks must be between 0 and 100.")

    elif stuMarks >= 90:
        print(f"{stuName} scored {stuMarks}/100 -> Grade A")

    elif stuMarks >= 80:
        print(f"{stuName} scored {stuMarks}/100 -> Grade B")

    elif stuMarks >= 70:
        print(f"{stuName} scored {stuMarks}/100 -> Grade C")

    elif stuMarks >= 50:
        print(f"{stuName} scored {stuMarks}/100 -> Grade D")

    else:
        print(f"{stuName} scored {stuMarks}/100 -> Grade F")


# ==============================================================
# PART B: TASKS
# ==============================================================


# --------------------------------------------------------------
# Task 1: Name Formatter (String Methods)
# --------------------------------------------------------------

# Ask the user to enter their full name. Then print:
#   - the name in uppercase          (use upper())
#   - the name in lowercase          (use lower())
#   - the name in title case         (use title())
#   - the total number of characters, including spaces (use len())
#   - how many times the letter "a" appears (use count())

userName = input("Enter your full name: ")

print("Uppercase:", userName.upper())
print("Lowercase:", userName.lower())
print("Title case:", userName.title())
print("Total characters:", len(userName))
print("Number of 'a':", userName.lower().count("a"))


# --------------------------------------------------------------
# Task 2: Email Breakdown (Indexing and Slicing)
# --------------------------------------------------------------

# Ask the user to enter an email address. Then print:
#   - the first character               (use indexing)
#   - the last character                (use negative indexing)
#   - the position of "@"               (use find())
#   - the username, the part before "@" (use slicing)
#   - the domain, the part after "@"    (use slicing)
#   - whether it is a Gmail address     (use endswith())

userMail = input("Enter your email: ")

firstCha = userMail[0]
lastCha = userMail[-1]
posA = userMail.find("@")
userName = userMail[:posA]
domain = userMail[posA + 1:]
isGmail = userMail.endswith("gmail.com")

print("First character:", firstCha)
print("Last character:", lastCha)
print("Position of @:", posA)
print("Username:", userName)
print("Domain:", domain)
print("Gmail address:", isGmail)


# --------------------------------------------------------------
# Task 3: Report Card (f-strings and Typecasting)
# --------------------------------------------------------------

# Ask the user for their name and marks in three subjects.
# Calculate total marks and percentage.

userName = input("Enter your name: ")

s1Marks = float(input("Enter marks for Subject 1: "))
s2Marks = float(input("Enter marks for Subject 2: "))
s3Marks = float(input("Enter marks for Subject 3: "))

obtainMarks = s1Marks + s2Marks + s3Marks
totalMarks = 300

percentage = (obtainMarks / totalMarks) * 100

print("----- Report Card -----")
print(f"Name: {userName}")
print(f"Total: {obtainMarks} out of {totalMarks}")
print(f"Percentage: {percentage:.2f}%")


# --------------------------------------------------------------
# Task 4: Grade Calculator (if, elif and else)
# --------------------------------------------------------------

# Grade scale:
#   85 to 100  -> A
#   70 to 84   -> B
#   55 to 69   -> C
#   40 to 54   -> D
#   0 to 39    -> F

marks = int(input("Enter your marks (0-100): "))

if marks > 100 or marks < 0:
    print("Invalid marks")

elif 85 <= marks <= 100:
    grade = "A"
    print("Grade:", grade)

elif 70 <= marks <= 84:
    grade = "B"
    print("Grade:", grade)

elif 55 <= marks <= 69:
    grade = "C"
    print("Grade:", grade)

elif 40 <= marks <= 54:
    grade = "D"
    print("Grade:", grade)

else:
    grade = "F"
    print("Grade:", grade)


# --------------------------------------------------------------
# Task 5: Login Checker (Nested Conditions)
# --------------------------------------------------------------

# Correct login details:
#   username: codestart
#   password: python123

userName = input("Enter username: ").strip().lower()
passWord = input("Enter password: ")

if userName == "codestart":

    if passWord == "python123":
        print("Login successful. Welcome to CodeStart!")

    else:
        print("Incorrect password. Please try again.")

else:
    print("Username not found.")


# ==============================================================
# Before you submit, check that:
#   [ ] Your name is written at the top of this file
#   [ ] The file is saved as mahnoor_rasheed_task_02.py
#   [ ] The whole file runs without errors
#   [ ] Your output matches the examples
# ==============================================================