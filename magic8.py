import random

numquestions = input("How many questions do you want to ask?")
try:
    intnumquestions = int(numquestions)
except:
    print("Not a valid integer!")
    quit()

for i in range(intnumquestions):
    question = input("Ask the Magic 8 Ball a question:")
    if question.lower() == "esc":
        print("Goodbye")
        quit()
        
    rand = random.randint(1, 3)

    if rand == 1:
        response = "Yes"
    elif rand == 2:
        response = "No"
    elif rand == 3:
        response = "Maybe"
    else:
        response = "Not a valid question!"
    print (response)