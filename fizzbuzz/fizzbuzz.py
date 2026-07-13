# First crack at FizzBuzz
# WORK IN PROGRESS
program_name = "FizzBuzzter1.0"

# Imports (I recon there must be a smarter way to do this, but I don't know how yet)
from fizzbuzz_utils import welcome_message
from fizzbuzz_utils import user_input
from fizzbuzz_utils import evaluate_input
from fizzbuzz_utils import data_overview
from fizzbuzz_utils import restart_status
from fizzbuzz_utils import dialogue_picker

# Initial startup promt
welcome_message(program_name)

# User inputs set the desired range
start_value, end_value = user_input()

# FizzBuzz start
amount_buzz, amount_fizz, amount_fizzbuzz = evaluate_input(start_value, end_value)

# Prints an overview of the data from the operation
data_overview(amount_buzz, amount_fizz, amount_fizzbuzz)

# Funny little dialogue in the end, that let's you go again with another range
status = restart_status()
bad_answer_count = 0

while status == "invalid":
    while bad_answer_count < 3:
        dialogue_picker(bad_answer_count, program_name)

        bad_answer_count = bad_answer_count + 1

        if not bad_answer_count == 2:
            restart_status() 

#while restart_status() == "invalid":
    
    #dialogue_picker(bad_answer_count, program_name)
    
    #print("invalid answer") # this line should start the dialogue loop

