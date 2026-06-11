from langchain.tools import tool

@tool
def attendance_calculator(
    total_classes: int,
    attended_classes: int
):
    """
    Calculate attendance percentage and eligibility.
    """

    percentage = (
        attended_classes / total_classes
    ) * 100

    if percentage >= 75:
        status = "Eligible for Exam"
    else:
        status = "Not Eligible for Exam"

    return (
        f"Attendance: {percentage:.2f}%\n"
        f"Status: {status}"
    )



@tool
def result_calculator(
    mark1: int,
    mark2: int,
    mark3: int,
    mark4: int,
    mark5: int
):
    """
    Calculate average marks, grade and pass/fail status.
    """

    avg = (mark1 + mark2 + mark3 + mark4 + mark5) / 5

    if avg >= 90:
        grade = "A"
    elif avg >= 75:
        grade = "B"
    elif avg >= 60:
        grade = "C"
    else:
        grade = "D"

    if avg >= 50:
        status = "Pass"
    else:
        status = "Fail"

    return (
        f"Average Marks: {avg:.2f}\n"
        f"Grade: {grade}\n"
        f"Result: {status}"
    )

@tool
def fee_balance_calculator(
    total_fee: int,
    amount_paid: int
):
    """
    Calculate pending fee amount.
    """

    pending_fee = total_fee - amount_paid

    return f"Pending Fee: ₹{pending_fee}"

@tool
def library_fine_calculator(
    delayed_days: int
):
    """
    Calculate library fine amount.
    """

    fine = delayed_days * 5

    return f"Fine Amount: ₹{fine}"

@tool
def hostel_fee_calculator(
    monthly_fee: int,
    months_stayed: int
):
    """
    Calculate total hostel fee.
    """

    total_fee = monthly_fee * months_stayed

    return f"Total Hostel Fee: ₹{total_fee}"
