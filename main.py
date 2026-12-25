import  json

with open("question.json","r",encoding="utf-8") as file:
    questions = json.load(file)
print(len(questions))
play_again = "yes"

while play_again == "yes":
    score = 0
     
    for item in questions:
      print("\n"+item["question"])
      print(item["options"])
      answer = input("enter your answer: ").strip().upper()
      while answer not in ["A","B","C","D"]:
        print("Invalid option! Please enter A,B,C or D.")
        answer = input("enter your answer: ").strip().upper()
        
      while answer !=item["answer"]:
            print("Wrong answer! Try again.")
            print(f" Hint:correct answer {item["answer"]}")
            answer = input("enter your answer: ").strip().upper()
            
      while answer not in ["A","B","C","D"]:
                    print("Invalid option! Please enter A,B,C or D.")
                    answer = input("enter your answer: ").strip().upper()
      print("Correct answer!")
      score +=1
      print("-"*20)
    print(f"Your final score: {score}/{len(questions)}")  
    play_again = input("Do you want to play again?(yes/no): ").lower()
    while play_again not in ["yes","no"]:
     print("Invalid input! Please enter yes or no.")
     play_again = input("Do you want to play again?(yes/no): ").lower()
print("Thanks for playing!")
     
