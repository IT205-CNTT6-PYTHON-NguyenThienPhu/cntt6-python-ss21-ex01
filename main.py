import logging
import sys

# cấu hình  log
logging.basicConfig(
    filename='momo_transactions.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S,%f'[:-3] 
)
class InvalidAmountError(Exception):
    pass

class InsufficientBalanceError(Exception):
    pass

class Wallet:
    def __init__(self):
        self.balance = 0.0
    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Attempted to process {amount} VND.")     
        self.balance += amount
        return self.balance
    def transfer(self, phone, amount):
        if amount <= 0:
            raise InvalidAmountError(f"Attempted to process {amount} VND.")       
        if amount > self.balance:
            raise InsufficientBalanceError(f"Attempted to transfer {amount} VND with balance {self.balance} VND.")           
        self.balance -= amount
        return self.balance
    def get_balance(self):
        """hàm lấy số dư"""
        return self.balance

def display_menu():
    """in menu ra màn hình"""
    print("========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("===============================================")

def main():
    my_wallet = Wallet()  
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == '1':
            print("--- NẠP TIỀN VÀO VÍ ---")
            try:
                amount_input = input("Nhập số tiền cần nạp: ")
                amount = float(amount_input)                
                my_wallet.deposit(amount)
                print(f"Nạp tiền thành công: +{amount:,.0f} VND")
                print(f"Số dư hiện tại: {my_wallet.get_balance():,.0f} VND")
                logging.info(f"Deposit successful: +{amount:.0f} VND. Current Balance: {my_wallet.get_balance():.0f}")
                
            except ValueError:
                print("Vui lòng nhập số tiền hợp lệ.")
                logging.error("ValueError: Invalid numeric input for deposit.")
            except InvalidAmountError as e:
                print("Số tiền giao dịch phải lớn hơn 0.")
                logging.error(f"InvalidAmountError: {e}")
                
        elif choice == '2':
            print("--- CHUYỂN TIỀN ---")
            phone = input("Nhập số điện thoại người nhận: ").strip()
            try:
                amount_input = input("Nhập số tiền cần chuyển: ")
                amount = float(amount_input)               
                my_wallet.transfer(phone, amount)
                
                # cảnh báo chuyển quá 10tr
                if amount >= 10000000:
                    logging.warning(f"High value transaction detected: {amount:.0f} VND to {phone}")               
                print(f"Chuyển tiền thành công tới số điện thoại {phone}.")
                print(f"Số tiền đã chuyển: {amount:,.0f} VND")
                print(f"Số dư còn lại: {my_wallet.get_balance():,.0f} VND")                
                logging.info(f"Transfer successful: -{amount:.0f} VND to {phone}. Current Balance: {my_wallet.get_balance():.0f}")
                
            except ValueError:
                print("Vui lòng nhập số tiền hợp lệ.")
                logging.error("ValueError: Invalid numeric input for transfer.")
            except InvalidAmountError as e:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
                logging.error(f"InvalidAmountError: {e}")
            except InsufficientBalanceError as e:
                print("Giao dịch thất bại: Số dư của bạn không đủ.")
                print(f"Số dư hiện tại: {my_wallet.get_balance():,.0f} VND")
                logging.error(f"InsufficientBalanceError: {e}")
                
        elif choice == '3':
            print("--- SỐ DƯ VÍ MOMO ---")
            print(f"Số dư hiện tại: {my_wallet.get_balance():,.0f} VND")
            logging.info(f"Balance checked. Current Balance: {my_wallet.get_balance():.0f}")
        elif choice == '4':
            print("Cảm ơn bạn đã sử dụng dịch vụ!")
            logging.info("System shutdown")
            sys.exit()
        else:
            print("Vui lòng chọn chức năng từ 1 đến 4.")

if __name__ == "__main__":
    main()