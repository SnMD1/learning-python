# First crack at FizzBuzz
# WORK IN PROGRESS
programName = "FizzBuzzter1.0"

# Imports (I recon there must be a smarter way to do this, but I don't know how yet)
from fizzbuzz_utils import welcomeMessage
from fizzbuzz_utils import userInput
from fizzbuzz_utils import evaluateInput
from fizzbuzz_utils import dataOverview
from fizzbuzz_utils import endScript
from fizzbuzz_utils import endDialogue

# Initial startup promt
welcomeMessage(programName)

# User inputs set the desired range
startValue, endValue = userInput()

# FizzBuzz start
amountBuzz, amountFizz, amountFizzBuzz = evaluateInput(startValue, endValue)

# Prints an overview of the data from the operation
dataOverview(amountBuzz, amountFizz, amountFizzBuzz)

# Funny little dialogue in the end, that let's you go again with another range
# This part is not yet finished
answerCount = endScript()

# Supposed to run the dialogue loop
# Doesn't work quite yet
while answerCount > 0:
    endDialogue(answerCount, programName)

