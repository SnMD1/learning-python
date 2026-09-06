POSITIONS = ["one", "ten", "hundred", "thousand", "", "", ""]

# Splits the given number into a list of numbers (ex. 4352 = [2, 5, 3, 4])
def split_num(num, base):
    result = []
    
    if num <= 0:
        result.append(0)
        result.append(0)

    while num > 0:

        result.append(num % base)
        
        num = num // base
    
    # Fixes missing value for index 1, when only one digit is given
    if len(result) == 1:
        result.append(0)

    return result


# Translates the first digit to text
def translate_ones(ones, tens):
    name_ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
     
    if tens == 0:
        result = name_ones[ones]

    elif tens == 1:
        result = name_ones[0]

    else:
        result = f"-{name_ones[ones]}"

    return result


# Translates the second digit to text
def translate_tens(ones, tens):
    name_tens  = ["",     "",       "twenty", "thirty",   "forty",    "fifty",   "sixty",   "seventy",   "eighty",   "ninety"]
    name_teens = ["ten",  "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]

    result = ""

    if tens == 1:
        result = f" {name_teens[ones]}"

    else:
        result = f" {name_tens[tens]}"
    
    return result


# Translates the rest of the digits to text
def translate_hundreds_up(lis):
    names_hundred_up = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    positions_hundred_up = POSITIONS[2:]

    lis_hundred_up = lis[2:]
    
    result = "" 
    
    # Actual translation
    if len(lis_hundred_up) > 0:
        j = 0

        for i in lis_hundred_up:

            if positions_hundred_up[j] != "":
                result = f"{names_hundred_up[i]} {positions_hundred_up[j]} {result}"

            j = j + 1
    
    return result

# Assembles the final string
def translate_to_txt(lis):
    ones = translate_ones(lis[0], lis[1])
    tens = translate_tens(lis[0], lis[1])
    rest = translate_hundreds_up(lis)

    string = ""
    
    if len(lis) == 1:
        string = ones

    elif len(lis) == 2:
        string = f"{ones}{tens}"

    elif len(lis) > 2:
        string = f"{rest}and{tens}{ones}" #Spaces already in {tens} and {ones} 
    
    return string


def main(chosen_number):
    
    chosen_base = 10

    if __name__ == "__main__":
        print("running function...")
        print(f"Chosen number is: {chosen_number}")
        print("")
    
    split_number = split_num(chosen_number, chosen_base)

    #if len(split_number) == 2 and split_number[0] == 0 and split_number[1] == 0:
        #print("zero")
        #return("zero")

    #else:   
        #print(translate_to_txt(split_number))
    return(translate_to_txt(split_number))
   
if __name__ == "__main__":
    main(10)
