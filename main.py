def ask_input(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("Please enter 'yes' or 'no'.")


def ask_int(prompt):
    while True:
        value = input(prompt).strip()
        try:
            return int(value)
        except ValueError:
            print("Please enter a valid whole number.")


def ask_float(prompt):
    while True:
        value = input(prompt).strip()
        try:
            return float(value)
        except ValueError:
            print("Please enter a valid number.")


def main():
    # 1) Ask for age
    age = ask_int("Enter student age: ")

    # 2) Ask residency-related conditions
    question_A = ask_input("Have you lived in California for last 2 years? (yes/no): ")
    question_B = ask_input("Have you worked in California at least 6 months? (yes/no): ")
    question_C = ask_input("Have your parents lived in California at least 1 year? (yes/no): ")
    question_D = ask_input("Have you volunteered for public cause in California with proof? (yes/no): ")

    # 3) Ask for household income
    household_income = ask_float("Enter household income: ")

    # Check age requirement
    if age >= 18 and age <= 24:
        # Check residency requirement
        if (question_A or question_B or question_C or question_D):
            print("Eligible for financial aid package.")
        else:
            # Dean's consideration
            if household_income < 5000:
                dean_approved = ask_input("Dean approved eligibility exception? (yes/no): ")
                if dean_approved:
                    print("Eligible for financial aid package (Dean's consideration).")
                else:
                    print("Not eligible (residency not met, Dean did not approve).")
            else:
                print("Not eligible (residency not met and income not below $5000).")
    else:
        print("Not eligible (age must be between 18 and 24).")


if __name__ == "__main__":
    main()