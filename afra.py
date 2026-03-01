# QUIZ MASTER GAME
# Developed by Afra
# Class 10 Project

print("================================")
print("        QUIZ MASTER GAME         ")
print("        Developed by Afra        ")
print("================================\n")

score = 0

# Question 1
print("1. What is the capital of India?")
print("A. Mumbai")
print("B. New Delhi")
print("C. Kolkata")
print("D. Chennai")

ans = input("Enter your answer (A/B/C/D): ").upper()
if ans == "B":
    print("Correct! ✅\n")
    score += 1
else:
    print("Wrong ❌ Correct answer is B. New Delhi\n")

# Question 2
print("2. Which device is known as the brain of the computer?")
print("A. Monitor")
print("B. Keyboard")
print("C. CPU")
print("D. Mouse")

ans = input("Enter your answer (A/B/C/D): ").upper()
if ans == "C":
    print("Correct! ✅\n")
    score += 1
else:
    print("Wrong ❌ Correct answer is C. CPU\n")

# Question 3
print("3. Which language is used to make this quiz game?")
print("A. C")
print("B. Java")
print("C. Python")
print("D. HTML")

ans = input("Enter your answer (A/B/C/D): ").upper()
if ans == "C":
    print("Correct! ✅\n")
    score += 1
else:
    print("Wrong ❌ Correct answer is C. Python\n")

# Question 4
print("4. What does RAM stand for?")
print("A. Read Access Memory")
print("B. Random Access Memory")
print("C. Run Access Memory")
print("D. Real Access Memory")

ans = input("Enter your answer (A/B/C/D): ").upper()
if ans == "B":
    print("Correct! ✅\n")
    score += 1
else:
    print("Wrong ❌ Correct answer is B. Random Access Memory\n")

# Final Result
print("================================")
print("          QUIZ COMPLETED         ")
print("================================")
print("Your Final Score:", score, "/ 4")

if score == 4:
    print("🏆 Excellent! You are a Quiz Master!")
elif score >= 2:
    print("👍 Good job! Keep learning.")
else:
    print("📘 Practice more to improve.")

print("\nThank you for playing!")
print("Game Developed by Afra ❤️")
