def run_quiz():
    score = 0

    questions = [
        {
            "question": "1. What is the capital of India?",
            "answer": "Delhi"
        },
        {
            "question": "2. Which language is used for Python programming?",
            "answer": "Python"
        },
        {
            "question": "3. How many days are there in a week?",
            "answer": "7"
        }
    ]

    for q in questions:
        print(q["question"])
        user_answer = input("Your Answer: ")

        if user_answer.lower() == q["answer"].lower():
            print("Correct!\n")
            score += 1
        else:
            print("Wrong! Correct Answer:", q["answer"], "\n")

    print("Quiz Completed!")
    print("Your Score:", score, "/", len(questions))

run_quiz()
