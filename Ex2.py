atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    global atm_vault_balance
    global user_account_balance
    print("--- SỐ DƯ TÀI KHOẢN ---\n"
          f"Tài khoản của bạn: {atm_vault_balance:,} VND\n"
          f"(Debug) Tiền mặt trong ATM: {user_account_balance:,} VND"
          )

def deposit_money(amount):
    global user_account_balance
    global atm_vault_balance
    user_account_balance+=amount
    atm_vault_balance += amount

def check_legal():
    while True:
        amount_of_money = input("Nhập số tiền: ").strip()
        if amount_of_money =="":
            print("Không được để trống dữ liệu")
        elif amount_of_money.isalpha():
            print("Số tiền cần là số nguyên")
        else:
            money = float(amount_of_money)
            if money <= 0:
                print("Số tiền cần là số nguyên dương")
            else:
                deposit_money(money)
                break
                
    
def check_withdrawal_rules(amount):
    global user_account_balance
    global atm_vault_balance
    global local_fee
    global minus_amount
    local_fee = 1100
    minus_amount = local_fee+amount
    if minus_amount >= user_account_balance:
        return "INSUFFICIENT_FUNDS"
    elif amount >= atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    elif minus_amount < user_account_balance and amount < atm_vault_balance:
        return "OK"
    

while True:
    check_decision = input("""============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
Vui lòng chọn giao dịch (1-4): """).strip()
    if check_decision == "":
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    elif check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                display_balances()
            case 2:
                check_legal()
                print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND")
            case 3:
                print("--- RÚT TIỀN ---")
                while True:
                    amount_of_money = input("Nhập số tiền: ").strip()
                    if amount_of_money =="":
                        print("Không được để trống dữ liệu")
                    elif amount_of_money.isalpha():
                        print("Số tiền cần là số nguyên")
                    else:
                        money = float(amount_of_money)
                        if money <= 0:
                            print("Số tiền cần là số nguyên dương")
                        elif money % 50000 != 0:
                            print("Tiền rút phải là bội số của 50,000")
                        else:
                            break
                if check_withdrawal_rules(money) == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif check_withdrawal_rules(money) == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư không đủ để thực hiện rút tiền")
                elif check_withdrawal_rules(money) == "OK":
                    user_account_balance -= minus_amount
                    atm_vault_balance -= money
                    print("Giao dịch đang xử lý...\n"
                          f"Phí giao dịch: {local_fee:,} VND\n"
                          f"Bạn đã rút thành công: {money:,} VND\n"
                          f"Số dư tài khoản còn lại: {user_account_balance:,} VND"
                          )

            case 4:
                print("Kết thúc giao dịch")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

'''
    Cách giải quyết các bẫy dữ liệu đề bài đưa ra:
    Bẫy 1 — Số tiền là bội số: Tại chức năng 3, tiền rút phải là bội số của 50,000. Nếu không, hàm kiểm tra trả về lỗi và hệ thống in ra: "Số tiền rút phải là bội số của 50,000".
    sử dụng if-else cho biến nhập số tiền muốn rút với điều kiện là chia hết cho 50000, nếu không báo lỗi và yêu cầu nhập lại
    Bẫy 2 — Nhập số âm: Tại chức năng 2 và 3, nếu khách hàng nhập số âm hoặc bằng 0 khi nạp/rút tiền, hiển thị "Số tiền không hợp lệ".
    cũng như ở bẫy 1, thêm một trường hợp if-else để kiểm tra liệu số nhập vào có phải số dương không 
'''