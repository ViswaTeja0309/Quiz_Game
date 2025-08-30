import random

print("--- QUIZ TIME ---")

while True:
    print("\nARE YOU READY TO START?")
    print("1: Yes")
    print("2: No")
    a = input("Select 1 or 2: ")

    if a == "2":
        print("\nOK, TRY AFTER SOME TIME.....")
        break
    elif a != "1":
        print("\nInvalid input. Please enter 1 or 2.")
        continue

    print("\nSelect the topic you want!")
    print("1) Sports")
    print("2) General Knowledge")
    print("3) Python")
    b = input("\nEnter your choice: ")
    s = 0  # score

    # ---------- SPORTS ----------
    if b == "1":
        print("\n🟢 SPORTS")

        sports_questions = [
            {
                "q": "Who is known as the God of Cricket?",
                "options": ["Virat Kohli", "MS Dhoni", "Sachin Tendulkar", "Rohit Sharma"],
                "answer": "3"
            },
            {
                "q": "What sport does Cristiano Ronaldo play?",
                "options": ["Basketball", "Football (Soccer)", "Tennis", "Baseball"],
                "answer": "2"
            },
            {
                "q": "How many players are on a cricket team?",
                "options": ["11", "7", "10", "15"],
                "answer": "1"
            },
            {
                "q": "Which cricketer is known as Captain Cool?",
                "options": ["MS Dhoni", "Rohit Sharma", "Virat Kohli", "Hardik"],
                "answer": "1"
            },
            {
                "q": "Which country has won the most Olympic gold medals in hockey?",
                "options": ["New Zealand", "Australia", "America", "India"],
                "answer": "4"
            }
        ]

        random.shuffle(sports_questions)

        for i, ques in enumerate(sports_questions, 1):
            print(f"\nQ{i}. {ques['q']}")
            for idx, option in enumerate(ques['options'], 1):
                print(f"{idx}) {option}")
            ans = input("Your answer: ")

            if ans == ques["answer"]:
                print("\n✅ Correct!")
                s += 1
            else:
                print("\n❌ Wrong!")

    # ---------- GENERAL KNOWLEDGE ----------
    elif b == "2":
        print("\n🟢 GENERAL KNOWLEDGE")

        gk_questions = [
            {
                "q": "What is the capital of India?",
                "options": ["New Delhi", "Mumbai", "Chennai", "Kolkata"],
                "answer": "1"
            },
            {
                "q": "Which is the largest planet in our Solar System?",
                "options": ["Earth", "Jupiter", "Saturn", "Mars"],
                "answer": "2"
            },
            {
                "q": "Who wrote the National Anthem of India?",
                "options": ["Mahatma Gandhi", "Rabindranath Tagore", "Jawaharlal Nehru", "Subhash Chandra Bose"],
                "answer": "2"
            },
            {
                "q": "Which is the longest river in the world?",
                "options": ["Amazon", "Ganga", "Nile", "Yangtze"],
                "answer": "3"
            },
            {
                "q": "Which is the smallest continent in the world?",
                "options": ["Europe", "Australia", "Antarctica", "South America"],
                "answer": "2"
            }
        ]

        random.shuffle(gk_questions)

        for i, ques in enumerate(gk_questions, 1):
            print(f"\nQ{i}. {ques['q']}")
            for idx, option in enumerate(ques['options'], 1):
                print(f"{idx}) {option}")
            ans = input("Your answer: ")

            if ans == ques["answer"]:
                print("\n✅ Correct!")
                s += 1
            else:
                print("\n❌ Wrong!")

    # ---------- PYTHON ----------
    elif b == "3":
        print("\n🟢 PYTHON")

        python_questions = [
            {
                "q": "Which keyword is used to define a function in Python?",
                "options": ["func", "def", "function", "lambda"],
                "answer": "2"
            },
            {
                "q": "What is the output of: print(2 ** 3)?",
                "options": ["6", "8", "9", "5"],
                "answer": "2"
            },
            {
                "q": "Which data type is immutable in Python?",
                "options": ["List", "Dictionary", "Set", "Tuple"],
                "answer": "4"
            },
            {
                "q": "Which module is used to generate random numbers in Python?",
                "options": ["math", "random", "os", "time"],
                "answer": "2"
            },
            {
                "q": "Which symbol is used for comments in Python?",
                "options": ["//", "/* */", "#", "<!-- -->"],
                "answer": "3"
            }
        ]

        random.shuffle(python_questions)

        for i, ques in enumerate(python_questions, 1):
            print(f"\nQ{i}. {ques['q']}")
            for idx, option in enumerate(ques['options'], 1):
                print(f"{idx}) {option}")
            ans = input("Your answer: ")

            if ans == ques["answer"]:
                print("\n✅ Correct!")
                s += 1
            else:
                print("\n❌ Wrong!")

    else:
        print("\nInvalid topic choice. Please select 1, 2 or 3.")
        continue

    print("\n✅ THANK YOU FOR PARTICIPATING!")
    print("🎯 Your Total Score:", s, "out of 5")

    retry = input("\nDo you want to play again? (yes/no): ")
    if retry.lower() != "yes":
        print("👋 Goodbye! See you next time.")
        break
