# Prints the title and a brief description of the program.
# Parameters: none
# Returns: none
def print_intro():
    print("----- Welcome to the Eye Color Genotype Analysis -----")
    print()
    print("This program uses the eye colors of you and your parents to estimate your possible genotype.")
    return

# Function that finds users likely genotype
# Parameters = user_info (list of str), maternal_info (list of str), paternal_info (list of str)
# Returns = likely_genotype (str)
def find_genotype(user_info, maternal_info, paternal_info):

    return likely_genotype

# Function that prints users genotype
# Parameters = likely_genotype (str)
# Returns = none
def print_results(likely_genotype):
    print("Your likely genotype is:", likely_genotype)

    return
 
# Function that prints files
# Parameters = likely_genotype (str)
# Return = none
def print_file_info(likely_genotype):
    try:
        infile = open("genotype_info.txt", "r")
    except FileNotFoundError:
        print("Genotype information file was not found.")
        return

    for line in infile:
        if likely_genotype in line:
            print(line.strip())
    infile.close()
    return

# Function that asks user if they want more information on the likely genotype
# Parameters = likely_genotype (str)
# Return = wants_info (boolean)
def get_more_info():
    i = 0

    while i != 1:
        wants_info = input("Do you want to enter more information? (yes/no): ").lower().strip()

        if wants_info == "yes":
            wants_info = True
            i += 1
        elif wants_info == "no":
            wants_info = False
            i += 1
        else:
            print("Invalid input. Please enter yes or no.")

    return wants_info

# Function that prints farewell
# Parameters = none    
# Return = none
def print_farewell( ):
    print("Thank you for using the Eye Color Genotype Analysis!")
    print("Goodbye!")
    return

# Function for main
# Parameters: none
# Return: none
def main():
    return