def main():
    # 1. Prompt for coupon amount
    try:
        coupon_input = float(input("Enter coupon amount as a decimal (e.g., .10 for 10%): "))
    except ValueError:
        print("Invalid input. Defaulting to 0.10.")
        coupon_input = 0.10

    # 2. Validate coupon (set to 10% if out of bounds)
    if coupon_input > 1.0 or coupon_input <= 0:
        coupon_amount = 0.10
        print("Coupon out of range. Setting to 10% default.")
    else:
        coupon_amount = coupon_input

    # 3. Prompt for weekly bills
    # Using list to store inputs more efficiently
    bills = []
    for i in range(1, 5):
        try:
            val = float(input(f"Enter grocery bill for Week {i}: "))
            bills.append(val)
        except ValueError:
            print("Invalid amount. Treating this week as $0.")
            bills.append(0.0)

    # 4. Calculations (Raw)
    monthly_total_raw = sum(bills)
    weekly_avg_raw = monthly_total_raw / 4

    # 5. Calculations (With Coupon)
    # Using (1 - coupon) gives the remaining balance due
    discount_multiplier = 1 - coupon_amount
    monthly_total_coupon = monthly_total_raw * discount_multiplier
    weekly_avg_coupon = weekly_avg_raw * discount_multiplier

    # 6. Display Results
    print("\n" + "="*30)
    print("GROCERY BILL SUMMARY")
    print("="*30)
    
    print(f"\n--- WITHOUT COUPON ---")
    print(f"Monthly Total:  ${monthly_total_raw:,.2f}")
    print(f"Weekly Average: ${weekly_avg_raw:,.2f}")

    print(f"\n--- WITH {coupon_amount*100:.0f}% COUPON ---")
    print(f"Monthly Total:  ${monthly_total_coupon:,.2f}")
    print(f"Weekly Average: ${weekly_avg_coupon:,.2f}")
    print("="*30)

if __name__ == "__main__":
    main()
