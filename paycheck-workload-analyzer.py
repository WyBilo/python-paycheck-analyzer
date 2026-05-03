def get_valid_hours():
    while True:
        hours = float(input("Enter hours worked: "))
        if hours > 0:
            return hours
        print("\nInvalid Hours. Please enter at least 1 hour.")


def get_valid_pay_rate():
    while True:
        rate = float(input("Enter pay rate: "))
        if rate > 0:
            return rate
        print("\nInvalid rate. Please enter a valid number.")


def get_workload_status(hours):
    if hours <= 20:
        return "Light Workload"
    elif hours <= 40:
        return "Normal Workload"
    elif hours <= 60:
        return "Heavy Workload"
    else:
        return "Overworked"


def calculate_total_pay(hours, rate):
    if hours <= 40:
        return hours * rate
    overtime_hours = hours - 40
    overtime_pay = overtime_hours * rate * 1.5
    return (40 * rate) + overtime_pay


def apply_job_bonus(job_type, total_pay):
    if job_type == "Storm":
        return total_pay * 1.20
    elif job_type == "Regular":
        return total_pay * 1.10
    return total_pay


def calculate_tax(gross_pay):
    return gross_pay * 0.2


def calculate_net_pay(gross_pay, tax):
    return gross_pay - tax

while True:
    print("\nPaycheck Analyzer")
    print("1. Calculate Pay Summary")
    print("2. Exit")

    choice = int(input("Enter option 1 or 2: "))

    if choice == 1:
        name = input("Name: ")
        hours = get_valid_hours()
        rate = get_valid_pay_rate()
        job_type = input("Enter job type (Storm, Regular, Maintenance): ").title()

        gross_pay = calculate_total_pay(hours, rate)
        gross_pay = apply_job_bonus(job_type, gross_pay)
        tax = calculate_tax(gross_pay)
        net_pay = calculate_net_pay(gross_pay, tax)
        workload = get_workload_status(hours)

        print("\n--- Pay Summary ---")
        print(f"Name: {name}")
        print(f"Hours Worked: {hours}")
        print(f"Pay Rate: ${rate:.2f}")
        print(f"Job Type: {job_type}")
        print(f"Workload Status: {workload}")
        print(f"Gross Pay: ${gross_pay:.2f}")
        print(f"Tax Withheld: ${tax:.2f}")
        print(f"Net Pay: ${net_pay:.2f}")

    elif choice == 2:
        print("\nGoodbye")
        break
    else:
        print("\nInvalid Option")