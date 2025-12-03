import json
import time




def load_questions():
    """
    Loads quiz questions from questions.json
    """
    try:
        with open("questions.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print(" ERROR: 'questions.json' file not found!")
        exit()



class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0
        self.total = len(questions)

    
    def start(self):
        print("\n========== ONLINE QUIZ / TEST APPLICATION ==========\n")
        user = input("Enter Your Name: ")
        print(f"\nHello {user}! Your test will start now.\n")
        print("Rules:")
        print("✔ You will get 10 seconds per question")
        print("✔ Each question has 4 options: A, B, C, D\n")

        time.sleep(2)

        for q in self.questions:
            self.ask_question(q)

        self.show_result()

    
    def ask_question(self, q):
        print("\n----------------------------------")
        print("Q.", q["question"])
        print("A)", q["A"])
        print("B)", q["B"])
        print("C)", q["C"])
        print("D)", q["D"])

        start = time.time()
        answer = input("\nYour Answer (A/B/C/D): ").strip().upper()
        end = time.time()

       
        if end - start > 10:
            print(" Time's up! No marks awarded.")
            return

       
        if answer == q["answer"]:
            print("✔ Correct!")
            self.score += 1
        else:
            print(f" Wrong! Correct answer is: {q['answer']}")

    
    def show_result(self):
        print("\n============== TEST COMPLETED ==============")
        print(f"Total Questions: {self.total}")
        print(f"Your Score: {self.score}/{self.total}")

        percentage = (self.score / self.total) * 100
        print(f"Percentage: {percentage:.2f}%")

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        else:
            grade = "D"

        print(f"Grade: {grade}")
        print("==========================================\n")




if __name__ == "__main__":
    questions = load_questions()
    quiz = Quiz(questions)
    quiz.start()
