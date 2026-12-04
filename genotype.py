def write_geno_file(wants_info, likely_genotype):
    if likely_genotype == "Blue Homozygous":
        pass
    return None


def get_info():
    user_info = input("Enter your eye color (brown, blue, green): ").lower().strip()
    maternal_info = input("Enter your mother's eye color (brown, blue, green): ").lower().strip()
    paternal_info = input("Enter your father's eye color (brown, blue, green): ").lower().strip()
    return user_info, maternal_info, paternal_info


def check_info(user_info, maternal_info, paternal_info):
    user_valid = user_info in ("brown", "blue", "green")
    maternal_valid = maternal_info in ("brown", "blue", "green")
    paternal_valid = paternal_info in ("brown", "blue", "green")

    while not (user_valid and maternal_valid and paternal_valid):
        print("Invalid input, must be brown, blue, or green...")
        user_info, maternal_info, paternal_info = get_info()
        user_valid = user_info in ("brown", "blue", "green")
        maternal_valid = maternal_info in ("brown", "blue", "green")
        paternal_valid = paternal_info in ("brown", "blue", "green")

    return True


def check_more_info(wants_info):
    return wants_info in ("yes", "no")


def print_farewell():
    print("Goodbye!")


def get_more_info(likely_genotype=None):
    wants_info = input("Do you want to enter more information? (yes/no): ").lower().strip()

    while not check_more_info(wants_info):
        print("Invalid input, must be yes or no...")
        wants_info = input("Do you want to enter more information? (yes/no): ").lower().strip()

    if wants_info == "yes":
        return write_geno_file(wants_info, likely_genotype)

    print_farewell()
    return None
            wants_info = input("Do you want to enter more information? (yes/no): ").lower().strip()
            more_info_valid = check_more_info(wants_info)
		
    return  
