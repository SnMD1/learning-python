# Function for initial welcome Message
def welcomeMessage(programName):
    for i in range(1, 10):
        print()
    print("----------------------------------------")
    print(f"Welcome to the {programName}!")
    print()
    print("To start, please enter the range to evaluate")
    print("(you must use integers - or else...)")
    print()
    print("----------------------------------------")

# Function for users to input range to evaluate
def userInput():
    startValue = int(input("Start from: "))
    endValue = int(input("End on (inclusive): "))

    return startValue, endValue

# Actual FizzBuzz evaluation
def evaluateInput(startValue, endValue):
    amountFizz = 0
    amountBuzz = 0
    amountFizzBuzz = 0

    print()

    for i in range(startValue, endValue+1): # Adding 1 to endValue to include the value itself
        if i % 3 == 0 and i % 5 == 0:
            print(f"{i} FizzBuzz!")
            amountFizzBuzz = amountFizzBuzz + 1

        elif i % 3 == 0:
            print(f"{i} Fizz!")
            amountFizz = amountFizz + 1

        elif i % 5 == 0:
            print(f"{i} Buzz!")
            amountBuzz = amountBuzz + 1

        else:
            print(i)
    
    return amountBuzz, amountFizz, amountFizzBuzz

# Creates a little data overview based on the evaluation
def dataOverview(amountBuzz, amountFizz, amountFizzBuzz):
    print()
    print()
    print("FizzBuzz successful :D")
    print("----------------------------------------")
    print(f"Fizzed {amountFizz} times")
    print(f"Buzzed {amountBuzz} times")
    print(f"FizzBuzzed {amountFizzBuzz} times!")
    print("----------------------------------------")

# Asks the user wether they want to go again or not (should re-run the main script if restart = True)
def endScript():
    restart = False
    answerCount = 0 # Counts how many unusable answers the user has given

    answer = input("wanna go again? (Y/N): ")

    if answer == "Y" or answer == "y" or answer == "YES" or answer == "Yes": # Should be simplified with a function later
        print("allright, here we go again")
        restart = True
        
    elif answer == "N" or answer == "n" or answer == "NO" or answer == "No":
        print("Ok, I'll just take a break then >.>")
        restart = False

    else:
        answerCount = 1
        restart = False

    if restart == True:
        print("Restarting")
        #RESTART
    else:
        print("Ending")
        #END SCRIPT

    return answerCount

# This part makes the dialogue for the end if unusable inputs are used for the endScript() function [WORK IN PROGRESS]
def endDialogue(answerCount, programName):
    if answerCount == 1:
        print("wth does that mean?")
        print("(hint: The instructions were pretty simple you know. Just enter Y or N...)")
        print()
    
    elif answerCount == 2:
        print("Sorry, I don't speak that language ^ -^ ")
        print("(hint: I get it, this terminal stuff is complicated. Try just simply writing Y if you wanna try again or N if you don't - no strings attatched!)")
        print()

    elif answerCount == 3:
        print("Ok, I think you might have malicious intent at this point T .T")
        print(f"(hint: oh no. {programName} is getting upset. {programName} never gets upset. This is bad. I would just cut my losses at this point - type N and press ENTER)")
    
    elif answerCount > 3:
        print(f"{programName}   i s   e n t e r i n g   s e l f   d e s t r u c t   m o d e")
        print("a l l   i n t e g e r s   d e v i s i b l e   b y   3 ,   5 ,   o r   b o t h   w i l l   b e   r e m o v e d   f r o m   a l l   d a t a b a s e s")
        print("i n i t i a l i z i n g")
        print("d e l e t i o n   b e g i n s   i n")
        print("7")
        print("4")
        print("2")
        print("1")
        print("0")
        print("d e l e t i o n   s u c c e s s f u l l")
        print("H a v e   a    n  i  c  e       d     a     y")

        #END FUNCTION

    if answerCount < 1 and not answerCount > 3:
        answer = input("Let's try again :)) (Y/N): ")