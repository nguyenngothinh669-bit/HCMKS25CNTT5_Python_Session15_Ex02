import sys

atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    """
    Displays the current user account balance and the ATM vault balance for debugging.
    
    Arguments: None
    Returns: None
    """
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    """
    Deposits a specific amount of money into the user account and updates the ATM vault.
    
    Arguments:
        amount (int): The amount of money to deposit.
        
    Returns:
        bool: True if the deposit was successful, False otherwise.
    """
    global user_account_balance, atm_vault_balance
    if amount <= 0:
        print("Số tiền không hợp lệ.")
        return False
        
    user_account_balance += amount
    atm_vault_balance += amount
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
    return True

def check_withdrawal_rules(amount):
    """
    Validates the withdrawal request against business logic and cash availability.
    
    Arguments:
        amount (int): The amount of money requested to withdraw.
        
    Returns:
        str: "INVALID_AMOUNT", "INVALID_MULTIPLIER", "INSUFFICIENT_FUNDS", "ATM_OUT_OF_CASH", or "OK".
    """
    if amount <= 0:
        return "INVALID_AMOUNT"
    if amount % 50000 != 0:
        return "INVALID_MULTIPLIER"
        
    fee = 1100
    total_deduction = amount + fee
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
        
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Executes the withdrawal by deducting balances and printing the transaction receipt.
    
    Arguments:
        total_deduction (int): The total amount to deduct from the user account (amount + fee).
        amount_to_dispense (int): The physical cash amount to deduct from the ATM vault.
        
    Returns: None
    """
    global user_account_balance, atm_vault_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def main():
    """
    The main program loop handling the ATM user interface and command execution.
    
    Arguments: None
    Returns: None
    """
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        choice = input("Vui lòng chọn giao dịch (1-4): ").strip()
        
        if choice == "1":
            display_balances()
        elif choice == "2":
            print("\n--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                deposit_money(amount)
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")
        elif choice == "3":
            print("\n--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))
                status = check_withdrawal_rules(amount)
                
                if status == "INVALID_AMOUNT":
                    print("Số tiền không hợp lệ.")
                elif status == "INVALID_MULTIPLIER":
                    print("Số tiền rút phải là bội số của 50,000.")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ.")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "OK":
                    fee = 1100
                    execute_withdrawal(amount + fee, amount)
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")
        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            sys.exit()
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")

if __name__ == "__main__":
    main()