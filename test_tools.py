from tools import *

print("Attendance Test")
print(
    attendance_calculator.invoke(
        {
            "total_classes": 90,
            "attended_classes": 72
        }
    )
)

print("\nResult Test")
print(
    result_calculator.invoke(
        {
            "mark1": 95,
            "mark2": 90,
            "mark3": 88,
            "mark4": 91,
            "mark5": 87
        }
    )
)

print("\nFee Test")
print(
    fee_balance_calculator.invoke(
        {
            "total_fee": 50000,
            "amount_paid": 35000
        }
    )
)

print("\nLibrary Test")
print(
    library_fine_calculator.invoke(
        {
            "delayed_days": 8
        }
    )
)

print("\nHostel Test")
print(
    hostel_fee_calculator.invoke(
        {
            "monthly_fee": 6000,
            "months_stayed": 5
        }
    )
)