import random
import time

questions = [
    {
        "q": "Python kis type ki language hai?",
        "options": ["A) Markup", "B) Programming", "C) Styling", "D) Database"],
        "ans": "B"
    },
    {
        "q": "print() ka use kis liye hota hai?",
        "options": ["A) Output", "B) Input", "C) Loop", "D) Error"],
        "ans": "A"
    },
    {
        "q": "List kis bracket me banti hai?",
        "options": ["A) ()", "B) {}", "C) []", "D) <>"],
        "ans": "C"
    },
    {
        "q": "Python file ka extension kya hota hai?",
        "options": ["A) .html", "B) .css", "C) .py", "D) .js"],
        "ans": "C"
    },
    {
        "q": "input() ka use kis liye hota hai?",
        "options": ["A) User se data lena", "B) Output dena", "C) Color change", "D) Image show"],
        "ans": "A"
    }
]

score = 0

print("=" * 45)
print("        WELCOME TO PYTHON QUIZ GAME")
print("=" * 45)

name = input("Enter your name: ")

print(f"\nHello {name}! Quiz start ho raha hai...")
time.sleep(1)

random.shuffle(questions)

for index, item in enumerate(questions, start=1):
    print("\n" + "-" * 45)
    print(f"Question {index}: {item['q']}")
    
    for option in item["options"]:
        print(option)
    
    user_answer = input("Your answer (A/B/C/D): ").upper()

    if user_answer == item["ans"]:
        print("✅ Correct Answer!")
        score += 1
    else:
        print(f"❌ Wrong Answer! Correct answer is {item['ans']}")

    time.sleep(0.5)

print("\n" + "=" * 45)
print("              QUIZ RESULT")
print("=" * 45)

print(f"Name: {name}")
print(f"Total Questions: {len(questions)}")
print(f"Your Score: {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage}%")

if percentage == 100:
    print("🏆 Excellent! You are Python Master!")
elif percentage >= 70:
    print("🔥 Great Job! Keep Learning!")
elif percentage >= 40:
    print("👍 Good Try! Practice more.")
else:
    print("📚 Need more practice. Don't give up!")

print("=" * 45)