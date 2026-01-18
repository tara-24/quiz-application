print("===================================")
print("      WELCOME TO THE QUIZ APP      ")
print("===================================")

# Function 1: Welcome screen
def show_welcome():
    print("===================================")
    print("      WELCOME TO THE QUIZ APP      ")
    print("===================================")
    name = input("Enter your name: ")
    print(f"\nHello {name}! Let's start the quiz 🚀")
    return name


# Function 2: Store questions
def get_questions(difficulty):

    if difficulty == "easy":
        return [
            {
                "question": "Which language is this quiz written in?",
                "options": ["A. Java", "B. C++", "C. Python", "D. HTML"],
                "answer": "C"
            }
        ]

    elif difficulty == "medium":
        return [
            {
                "question": "What is 5 * 6?",
                "options": ["A. 11", "B. 20", "C. 30", "D. 60"],
                "answer": "C"
            },
            {
                "question": "Which keyword is used to define a function in Python?",
                "options": ["A. func", "B. def", "C. function", "D. define"],
                "answer": "B"
            }
        ]

    elif difficulty == "hard":
        return [
            {
                "question": "What is the output of print(2 ** 3)?",
                "options": ["A. 6", "B. 8", "C. 9", "D. 16"],
                "answer": "B"
            }
        ]





# Function 3: Run the quiz
def run_quiz(questions):
    score = 0

    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)

        user_answer = input("Your answer (A/B/C/D): ").upper()

        if user_answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! Correct answer is {q['answer']}")

    return score


# Function 4: Show final result
def show_result(score, total):
    print("\n==============================")
    print("Quiz Finished! 🎉")
    print(f"Your Score: {score}/{total}")
    print("==============================")

def save_result(name, score, total):
    with open("quiz_results.txt", "a") as file:
        file.write(f"Name: {name}, Score: {score}/{total}\n")
def choose_difficulty():
    print("\nChoose Difficulty Level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    while True:
        choice = input("Enter choice (1/2/3): ")

        if choice == "1":
            return "easy"
        elif choice == "2":
            return "medium"
        elif choice == "3":
            return "hard"
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

# -------- MAIN PROGRAM --------
# -------- MAIN PROGRAM --------

name = show_welcome()
difficulty = choose_difficulty()
questions = get_questions(difficulty)

score = run_quiz(questions)

show_result(score, len(questions))
save_result(name, score, len(questions))




 