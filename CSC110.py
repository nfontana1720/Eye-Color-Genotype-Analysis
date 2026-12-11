# Julia Dussault and Natalia Fontana
# CSC 110 Project - Eye Color Genotype Analysis
# Due: 12/14/26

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
    if user_info == "blue":
        likely_genotype = "Blue Homozygous"
    elif user_info == "green":
        if maternal_info == "green" and paternal_info == "green":
            likely_genotype = "Unknown"
        else:
            likely_genotype = "Green Heterozygous"
    elif user_info == "brown":
        if maternal_info == "brown" and paternal_info == "brown":
            likely_genotype = "Unknown"
        else:
            likely_genotype = "Brown Heterozygous"

    return likely_genotype

# Function that prints users genotype
# Parameters = likely_genotype (str)
# Returns = none
def print_results(likely_genotype):
    print("----- Results -----")
    print("Your likely genotype is:", likely_genotype)

    return
 
# Function that prints files
# Parameters = likely_genotype (str), file (str)
# Return = none
def print_file_info(likely_genotype, file):
    infile = open(file, "r")
    for line in infile:
        print(line.strip())
    infile.close()
    return

# Function that asks user if they want more information on the likely genotype
# Parameters = none
# Return = wants_info (boolean)
def get_more_info():
    i = 0
    print()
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
    print()
    return wants_info

# Function that prints farewell
# Parameters = none    
# Return = none
def print_farewell( ):
    print()
    print("Thank you for using the Eye Color Genotype Analysis!")
    print("Goodbye!")
    return

# Function that writes file on users genotype
# Parameters = wants_info, likely_genotype
# Return = file 
def write_geno_file(wants_info, likely_genotype):
    if wants_info:
        file = "genotype.txt"
        geno_file = open(file, "w")
        geno_file.write("---- Genotype Information ----\n")
        if likely_genotype == "Blue Homozygous":
            geno_file.write("- Both of your eye color alleles code for blue\n")
            geno_file.write("- You have a 100% chance of passing on a blue eye color allele to your offspring\n")
            geno_file.write("- Fun fact: Your genotype is a result of a genetic mutation!\n")
        elif likely_genotype == "Brown Heterozygous":
            geno_file.write("- One of your eye color alleles codes for brown, while the other codes for a recessive eye color.\n")
            geno_file.write("- You have a 50% chance of passing on a brown eye color allele to your offspring.\n")
            geno_file.write("- Fun fact: If your offspring inherits the brown allele from you, they will have brown eyes.\n")
        elif likely_genotype == "Green Heterozygous":
            geno_file.write("- One of your eye color alleles codes for green, while the other codes for blue eyes.\n")
            geno_file.write("- Green eyes only occur under unique genetic conditions, and it involves partial pigmentation.\n")
            geno_file.write("- Fun fact: Even though the green eye color allele is dominant over the blue eye color allele, it is the most rare eye color.\n")
        elif likely_genotype == "Unknown":
            geno_file.write("--- This program is unable to definitively determine your genotype ---\n")
            geno_file.write("- This is because your eye color and your parents' eye colors do not determine whether you are homozygous or heterozygous.\n")
        geno_file.close()
        return file

# Function to take in users personal and familiar eye color informations
# Parameters = none
# Return = user_info (str), maternal_info (str), paternal_info (str)
def get_info():
    user_info = input("Enter your eye color (brown, blue, green): ").lower().strip()
    maternal_info = input("Enter your mother's eye color (brown, blue, green): ").lower().strip()
    paternal_info = input("Enter your father's eye color (brown, blue, green): ").lower().strip()
    print()
    return user_info, maternal_info, paternal_info

# Function that checks that user’s info is valid
# Parameters = user_info (str), maternal_info (str), paternal_info (str)
# Return = valid (boolean)
def check_info(user_info, maternal_info, paternal_info):
    user_valid = False
    maternal_valid = False
    paternal_valid = False
    valid = False
    if user_info == "brown" or user_info == "blue" or user_info == "green":
        user_valid = True
    if maternal_info == "brown" or maternal_info == "blue" or maternal_info == "green":
        maternal_valid = True
    if paternal_info == "brown" or paternal_info == "blue" or paternal_info == "green":
        paternal_valid = True

    if user_valid and maternal_valid and paternal_valid:
        valid = True
    else:
        print("Invalid input, must be brown, blue, or green...")
        print()

    return valid
	
# Function for main
# Parameters: none
# Return: none
def main():
    print_intro()
    user_info, maternal_info, paternal_info = get_info()
    valid = check_info(user_info, maternal_info, paternal_info)
    while valid == False:
        user_info, maternal_info, paternal_info = get_info()
        valid = check_info(user_info, maternal_info, paternal_info)

    likely_genotype = find_genotype(user_info, maternal_info, paternal_info)
    print_results(likely_genotype)

    wants_info = get_more_info()
    if wants_info:
        file = write_geno_file(wants_info, likely_genotype)
        print_file_info(likely_genotype, file)
    print_farewell()
    return

if __name__ == "__main__":
    main()