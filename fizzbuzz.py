# First crack at FizzBuzz
dataset = {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15} #Defining the dataset manually for now

#Setting variables for overview data
amountFizz = 0
amountBuzz = 0
amountFizzBuzz = 0

#============================================
# FizzBuzz start

for i in dataset:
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
# FizzBuzz end

#============================================
# This part prints an overview of the data from the operation
print()
print("FizzBuzz successful :D")
print("----------------------------------------")
print(f"printed Fizz {amountFizz} times")
print(f"printed Buzz {amountBuzz} times")
print(f"printed FizzBuzz {amountFizzBuzz} times")
print("----------------------------------------")
print("wanna go again?")
