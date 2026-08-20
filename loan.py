"""
Banking Loan Approval System
Development program: loan_processing_system.py
"""

def main():
    print("=== Banking Loan Approval System ===")

    # Inputs
    customer_id = input("Enter Customer ID: ")
    age = int(input("Enter Age: "))
    monthly_salary = float(input("Enter Monthly Salary ($): "))
    existing_loan_emi = float(input("Enter Existing Loan Monthly EMI ($): "))
    credit_score = int(input("Enter Credit Score (300-850): "))
    employment_type = input("Enter Employment Type (Salaried/Self-Employed): ").strip()
    requested_loan_amount = float(input("Enter Requested Loan Amount ($): "))
    loan_tenure = int(input("Enter Loan Tenure (in months): "))

    # 1. Calculate Interest Rate based on Credit Score and Employment Type
    if credit_score >= 750:
        annual_interest_rate = 7.5 if employment_type.lower() == "salaried" else 8.5
    elif credit_score >= 650:
        annual_interest_rate = 10.0 if employment_type.lower() == "salaried" else 11.5
    elif credit_score >= 550:
        annual_interest_rate = 13.0 if employment_type.lower() == "salaried" else 14.5
    else:
        annual_interest_rate = 18.0  # High risk

    # 2. Calculate Estimated EMI for requested loan
    monthly_interest_rate = (annual_interest_rate / 12) / 100
    
    if monthly_interest_rate > 0:
        requested_emi = (requested_loan_amount * monthly_interest_rate * ((1 + monthly_interest_rate) ** loan_tenure)) / \
                        (((1 + monthly_interest_rate) ** loan_tenure) - 1)
    else:
        requested_emi = requested_loan_amount / loan_tenure

    # 3. Calculate Debt-to-Income (DTI) Ratio
    total_monthly_obligations = existing_loan_emi + requested_emi
    dti_ratio = (total_monthly_obligations / monthly_salary) * 100

    # 4. Calculate Maximum Eligible Loan Amount
    max_allowed_emi_ratio = 0.40 if credit_score >= 650 else 0.35
    max_allowed_total_emi = monthly_salary * max_allowed_emi_ratio
    max_available_emi_for_new_loan = max_allowed_total_emi - existing_loan_emi
    
    eligible_loan_amount = 0.0
    if max_available_emi_for_new_loan > 0:
        if monthly_interest_rate > 0:
            eligible_loan_amount = (max_available_emi_for_new_loan * (((1 + monthly_interest_rate) ** loan_tenure) - 1)) / \
                                   (monthly_interest_rate * ((1 + monthly_interest_rate) ** loan_tenure))
        else:
            eligible_loan_amount = max_available_emi_for_new_loan * loan_tenure

    # 5. Determine Approval/Rejection Status
    status = "Approved"
    rejection_reasons = []

    if age < 21 or age > 65:
        status = "Rejected"
        rejection_reasons.append("• Age must be between 21 and 65 years.")
    if credit_score < 600:
        status = "Rejected"
        rejection_reasons.append("• Credit score is too low (Minimum required: 600).")
    if dti_ratio > 45.0:
        status = "Rejected"
        rejection_reasons.append(f"• Debt-to-Income (DTI) ratio exceeds safety threshold of 45% (Current: {dti_ratio:.2f}%).")
        
    if status == "Approved" and requested_loan_amount > eligible_loan_amount:
        status = "Approved with Conditions (Reduced Amount)"

    # Output Results
    print("\n" + "=" * 40)
    print("        LOAN PROCESSING REPORT          ")
    print("=" * 40)
    print(f"Customer ID:          {customer_id}")
    print(f"Application Status:   {status}")
    
    if status == "Rejected":
        print("Reason(s) for Denial:")
        for reason in rejection_reasons:
            print(reason)
    else:
        if "Reduced Amount" in status:
            print(f"Requested Amount:     ${requested_loan_amount:,.2f}")
            print(f"Approved Amount:      ${eligible_loan_amount:,.2f}")
            print(f"Calculated EMI:       ${max_available_emi_for_new_loan:,.2f}/month")
        else:
            print(f"Approved Amount:      ${requested_loan_amount:,.2f}")
            print(f"Calculated EMI:       ${requested_emi:,.2f}/month")
            
        print(f"Assigned Interest Rate: {annual_interest_rate:.2f}% APR")
        print(f"Debt-to-Income (DTI):   {dti_ratio:.2f}%")
        print(f"Max Eligible Limit:   ${eligible_loan_amount:,.2f}")
        
    print("=" * 40)

if __name__ == "__main__":
    main()
