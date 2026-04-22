#Program to develop a quiz game that asks users multiple choice questions and scores them.
import random

def run_quiz():
    #1.Pre-defined set of questions
    questions= [

        {
            "question": "What is the capital of India?",
            "options": ["A.Berlin", "B. Madrid" , "C. New Delhi ", "D. Rome"],
            "answer": "C"
        },
        {
            "question" : "Which programming langugage  is known for it's readability?",
            "options": ["A.C++", "B.Python", "C. Java", "D.Assembly"],
            "answer":"B"
        },
        {
           "question" : "What is 5+5 ?",
            "options": ["A.10", "B.15", "C.11", "D.13"],
            "answer":"A"
        }
    ]
    #randomization
    random.shuffle(questions)
    score = 0

    print("welcome to the python Quiz game!")
    print("Please type the letter of your answer (A, B, C, Or  D) .\n")
    
    
    #Loops and conditional logic
    for i , q in enumerate(questions):
        print(f"Question {i + 1}: {q['question']}")
        for option in q['options']:
            print(option)

        #Input and output exceptional handling
        while True:
            user_answer = input("your answer:").strip().upper()
            if user_answer in["A", "B", "C", "D"]:
             break  
            else:
                print("Invald input! Please choose A, B, C, or , D.")
        #To check if the answer is correct

        if user_answer == q['answer']:
            print("correct! \n")
            score += 1
        else:
            print(f"wrong . the correct answer was {q['answer']}.\n")
 
    #final score
    print("---quiz over---")
    percentage = (score / len(questions)) * 100
    print(f"Your final score is :{score}/{len(questions)}")
    print(f"Grade: {percentage}%")

#start the program
if __name__ ==  "__main__" :
    run_quiz()
                  
        
     
        
