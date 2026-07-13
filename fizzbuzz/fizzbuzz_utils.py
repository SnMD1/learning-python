# Function for initial welcome Message
def welcome_message(program_name):
    for i in range(1, 10):
        print()
    print("----------------------------------------")
    print(f"Welcome to the {program_name}!")
    print()
    print("To start, please enter the range to evaluate")
    print("(you must use integers - or else...)")
    print()
    print("----------------------------------------")

# Function for users to input range to evaluate
def user_input():
    start_value = int(input("Start from: "))
    end_value = int(input("End on (inclusive): "))

    return start_value, end_value

# Actual FizzBuzz evaluation
def evaluate_input(start_value, end_value):
    amount_fizz = 0
    amount_buzz = 0
    amount_fizzbuzz = 0

    print()

    for i in range(start_value, end_value + 1): # Adding 1 to end_value to include the value itself
        if i % 3 == 0 and i % 5 == 0:
            print(f"{i} FizzBuzz!")
            amount_fizzbuzz = amount_fizzbuzz + 1

        elif i % 3 == 0:
            print(f"{i} Fizz!")
            amount_fizz = amount_fizz + 1

        elif i % 5 == 0:
            print(f"{i} Buzz!")
            amount_buzz = amount_buzz + 1

        else:
            print(i)
    
    return amount_buzz, amount_fizz, amount_fizzbuzz

# Creates a little data overview based on the evaluation
def data_overview(amount_buzz, amount_fizz, amount_fizzbuzz):
    print()
    print()
    print("FizzBuzz successful :D")
    print("----------------------------------------")
    print(f"Fizzed {amount_fizz} times")
    print(f"Buzzed {amount_buzz} times")
    print(f"FizzBuzzed {amount_fizzbuzz} times!")
    print("----------------------------------------")

def eval_answer(answer):
    if answer == "Y" or answer == "y" or answer == "YES" or answer == "Yes":
        return 1

    elif answer == "N" or answer == "n" or answer == "NO" or answer == "No":
        return 2
    
    else:
        return 3

def restart_status():
    answer = input("wanna go again? (Y/N): ")

    if answer == "Y" or answer == "y" or answer == "YES" or answer == "Yes":
        print("allright, here we go again ;3")
        status = "restart"
            
    elif answer == "N" or answer == "n" or answer == "NO" or answer == "No":
        print("ok, I'll just take a break then >.>")
        status = "stop"

    else:
        print("invalid")
        status = "invalid"
    
    return status

dialogues = [
    "one",
    "two",
    "three"
]

def dialogue_picker(bad_answer_count, program_name):
    
    print(dialogues[bad_answer_count])

# Asks the user wether they want to go again or not (should re-run the main script if restart = True)
def end_script(program_name):
    restart = False
    badAnswerCount = 0 # Counts how many unusable answers the user has given

    while not restart:
        if badAnswerCount == 0:
            answer = input("wanna go again? (Y/N): ")
            print()
        
        elif 0 < badAnswerCount < 5:
            if badAnswerCount == 1:
                print("wth does that mean?")
                print("(hint: I get it, this terminal stuff is complicated. Try just simply writing Y if you wanna try again or N if you don't - no strings attatched!)")
                print()
                print()

                print("Let's try again :)")
                answer = input("Do you want to try again? (Y/N): ")
                print()

            elif badAnswerCount == 2:
                print("Sorry, I don't speak that language ^ -^ ")
                print("(hint: The instructions were pretty simple you know. Just enter Y or N...)")
                print()
                print()

                print("Let's try again :)")
                answer = input("Do you want to try again? (Y/N): ")
                print()

            elif badAnswerCount == 3:
                print("Ok, I think you might have malicious intent at this point T .T")
                print(f"(hint: oh no. {programName} is getting upset. {programName} never gets upset. This is bad. I would just cut my losses at this point - type N and press ENTER)")
                print()
                print()

                print("Let's try again :)")
                answer = input("Do you want to try again? (Y/N): ")
                print()

            elif badAnswerCount == 4:
                print("oh no...")
                print()
                print(f"{programName}   i s   e n t e r i n g   s e l f   d e s t r u c t   m o d e")
                print("a l l   i n t e g e r s   d e v i s i b l e   b y   3 ,   5 ,   o r   b o t h   w i l l   b e   r e m o v e d   f r o m   a l l   g l o b a l   d a t a b a s e s")
                print("i n i t i a l i z i n g")
                print()
                print("d e l e t i o n   b e g i n s   i n")
                print("7")
                print("4")
                print("2")
                print("1")
                print("0")
                print("d e l e t i o n   s u c c e s s f u l l")
                print("H a v e   a    n  i  c  e       d     a     y")
                print()

        if answer == "Y" or answer == "y" or answer == "YES" or answer == "Yes": # Should be simplified with a function later
            print("allright, here we go again ;3")
            restart = True
            
        elif answer == "N" or answer == "n" or answer == "NO" or answer == "No":
            print("ok, I'll just take a break then >.>")
            restart = False

        else:
            answer = None
            badAnswerCount = badAnswerCount + 1
            restart = False

