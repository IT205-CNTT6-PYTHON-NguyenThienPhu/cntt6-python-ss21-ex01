import unittest
from main import Wallet, InvalidAmountError, InsufficientBalanceError

class TestWalletLogic(unittest.TestCase):
    def test_deposit_success(self):
        # Kiểm tra chức năng nạp tiền có cộng đúng số dư không
        wallet = Wallet()
        wallet.deposit(500000)
        self.assertEqual(wallet.get_balance(), 500000)

    def test_transfer_insufficient_balance(self):
        # Kiểm tra chức năng chuyển tiền có báo lỗi khi số dư không đủ không
        wallet = Wallet()
        wallet.deposit(300000) # Nạp  300k
        
        # Thử chuyển 500k và nó sẽ văng ra lỗi InsufficientBalanceError
        with self.assertRaises(InsufficientBalanceError):
            wallet.transfer("0987654321", 500000)

    def test_invalid_amount(self):
        # Kiểm tra chức năng nạp & chuyển tiền có báo lỗi khi nhập số âm không
        wallet = Wallet()
        # nạp số âm
        with self.assertRaises(InvalidAmountError):
            wallet.deposit(-50000)
        #thử nạp tiền dương nghiệm thu, sau đó chuyển số âm
        wallet.deposit(100000)
        with self.assertRaises(InvalidAmountError):
            wallet.transfer("0987654321", -20000)

if __name__ == "__main__":
    unittest.main()