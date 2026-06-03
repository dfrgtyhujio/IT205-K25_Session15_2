atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    """
        In ra màn hình số dư tài khoản hiện tại của người dùng.
        Đồng thời hiển thị số dư trong ATM để phục vụ mục đích debug.
    """
    print(f'Tài khoản của bạn: {user_account_balance:,} VND')
    print(f'(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND')
    
    
def deposit_money(amount):
    """
        Nạp tiền vào tài khoản người dùng và cây ATM
    """
    global user_account_balance, atm_vault_balance
    
    user_account_balance += amount
    atm_vault_balance += amount
    
    print(f'Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.')
    
    
def check_withdrawal_rules(amount):
    """
        Kiểm tra các điều kiện rút tiền.
        Trả về chuỗi trạng thái tương ứng để hàm main xử lý điều hướng.
    """
    fee = 1100
    total_deduction = amount + fee

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    return "OK"

def execute_withdrawal(total_deduction, amount):
    """
        Thực hiện trừ tiền trên hệ thống và in biên lai chi tiết cho khách hàng.
    """
    global user_account_balance, atm_vault_balance
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount
        
    print(f"Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            print('--- SỐ DƯ TÀI KHOẢN ---')
            display_balances()

        elif choice == "2":
            print('--- NẠP TIỀN ---')
            while True:
                amount = input("Nhập số tiền muốn nạp: ")
                if not amount.isdigit() or int(amount) <= 0:
                    print("Số tiền không hợp lệ")
                else:
                    amount = int(amount)
                    break
                
            deposit_money(amount)

        elif choice == "3":
            print('--- RÚT TIỀN ---')
            while True:
                amount = input("Nhập số tiền muốn rút: ")
                if not amount.isdigit() or int(amount) <= 0:
                    print("Số tiền không hợp lệ")
                elif int(amount) % 50000 != 0:
                    print("Số tiền rút phải là bội số của 50,000")
                else:
                    amount = int(amount)
                    break
                
            print("Giao dịch đang xử lý...")
            
            status = check_withdrawal_rules(amount)
            
            if status == "ATM_OUT_OF_CASH":
                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
            elif status == "INSUFFICIENT_FUNDS":
                print("Giao dịch thất bại: Số tiền rút vượt quá số dư tài khoản.")
            elif status == "OK":
                fee = 1100
                total_deduction = amount + fee
                execute_withdrawal(total_deduction, amount)
                

        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 4.")
            
if __name__ == "__main__":
    main()