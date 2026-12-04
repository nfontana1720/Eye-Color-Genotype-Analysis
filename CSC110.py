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
    infile = open("genotype_info.txt", "r")

    for line in infile:
        if likely_genotype in line:
            print(line)
    infile.close()

	return 

 
# Function that prints files
# Parameters = likely_genotype (str)
# Return = none
def print_file_info(likely_genotype):
        
        infile = open("genotype_info.txt", "r")



        for line in infile:
            if likely_genotype in line:
                print(line)
        infile.close()
	return


# Function that checks if the user’s input is valid
# Parameters = wants_info
# Return = more_info_valid (boolean)
def check_more_info(wants_info):
    i = 0 
    
    while i != 1:
        if wants_info == "yes":
            more_info_valid = True
            i += 1
        elif wants_info == "no":
            more_info_valid = False
            i += 1
        else:
            print("Invalid input. Please enter yes or no.")

    return more_info_valid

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