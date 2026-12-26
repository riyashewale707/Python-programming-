#---------------------KON BANEGA CROREPATI-------------------------------------------
questions=[
    "1.Who invented the telephone?",
    "2.Which language is popular for AI/ML?",
    "3.What is the brain of a computer?"
]

options=[
    "A) Graham bell, B) Edison, C) Newton, D) None of These",
    "A) C++, B) HTML, C) Python, D) Java",
    "A) keyboard, B) Mouse, C) Monitor, D) CPU",
]

Ans=["A", "C", "D"]
prize_money=[100000, 1000000, 10000000]
total_money=0
print("WELCOME TO THE KBC QUIZ GAME!")

for i in range(len(questions)):
    print("\n" + questions[i])
    print(options[i])
    
    final_ans = input("Enter your option (A, B, C, or D): ").upper()
    
    if Ans[i] == final_ans:
        total_money += prize_money[i]
        print("Correct! You won Rs.", total_money)
    else:
        print("Wrong answer! Game Over.")
        break

print("\nFinal amount you are taking home: Rs.", total_money)
print("CONGRATULATION....")



