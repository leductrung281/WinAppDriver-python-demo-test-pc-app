"""
Calculator Page - Page Object cho ứng dụng Calculator của Windows.
"""
from utils.winappdriver import WinAppDriver
from pages.base_page import BasePage


class CalculatorPage(BasePage):
    """Page Object cho Windows Calculator app."""
    
    # ==================== Locators ====================
    # Format: (by_type, value)
    # by_type: "name", "accessibility id", "class name", "xpath"
    
    # Number buttons
    BTN_ZERO = ("name", "Zero")
    BTN_ONE = ("name", "One")
    BTN_TWO = ("name", "Two")
    BTN_THREE = ("name", "Three")
    BTN_FOUR = ("name", "Four")
    BTN_FIVE = ("name", "Five")
    BTN_SIX = ("name", "Six")
    BTN_SEVEN = ("name", "Seven")
    BTN_EIGHT = ("name", "Eight")
    BTN_NINE = ("name", "Nine")
    
    # Operator buttons
    BTN_PLUS = ("name", "Plus")
    BTN_MINUS = ("name", "Minus")
    BTN_MULTIPLY = ("name", "Multiply by")
    BTN_DIVIDE = ("name", "Divide by")
    BTN_EQUALS = ("name", "Equals")
    BTN_CLEAR = ("name", "Clear")
    BTN_CLEAR_ENTRY = ("name", "Clear entry")
    BTN_BACKSPACE = ("name", "Backspace")
    
    # Special buttons
    BTN_DECIMAL = ("name", "Decimal separator")
    BTN_NEGATE = ("name", "Negate")
    BTN_PERCENT = ("name", "Percent")
    BTN_SQUARE_ROOT = ("name", "Square root")
    BTN_SQUARE = ("name", "Square")
    BTN_RECIPROCAL = ("name", "Reciprocal")
    
    # Display - sử dụng AutomationId
    RESULT_DISPLAY = ("accessibility id", "CalculatorResults")
    
    # Số mapping
    NUMBER_BUTTONS = {
        "0": BTN_ZERO,
        "1": BTN_ONE,
        "2": BTN_TWO,
        "3": BTN_THREE,
        "4": BTN_FOUR,
        "5": BTN_FIVE,
        "6": BTN_SIX,
        "7": BTN_SEVEN,
        "8": BTN_EIGHT,
        "9": BTN_NINE,
    }
    
    # Operator mapping
    OPERATOR_BUTTONS = {
        "+": BTN_PLUS,
        "-": BTN_MINUS,
        "*": BTN_MULTIPLY,
        "x": BTN_MULTIPLY,
        "/": BTN_DIVIDE,
        "=": BTN_EQUALS,
    }
    
    def __init__(self, driver: WinAppDriver):
        """Khởi tạo CalculatorPage."""
        super().__init__(driver)
    
    # ==================== Number Input Methods ====================
    
    def click_number(self, number: str):
        """
        Click vào nút số.
        
        Args:
            number: Số cần click (0-9)
        """
        if number in self.NUMBER_BUTTONS:
            self.click(self.NUMBER_BUTTONS[number])
        else:
            raise ValueError(f"Invalid number: {number}")
    
    def enter_number(self, number: str):
        """
        Nhập một số nhiều chữ số.
        
        Args:
            number: Số cần nhập (ví dụ: "123")
        """
        for digit in str(number):
            if digit == ".":
                self.click(self.BTN_DECIMAL)
            elif digit == "-":
                self.click(self.BTN_NEGATE)
            else:
                self.click_number(digit)
    
    # ==================== Operator Methods ====================
    
    def click_plus(self):
        """Click nút Plus (+)."""
        self.click(self.BTN_PLUS)
    
    def click_minus(self):
        """Click nút Minus (-)."""
        self.click(self.BTN_MINUS)
    
    def click_multiply(self):
        """Click nút Multiply (×)."""
        self.click(self.BTN_MULTIPLY)
    
    def click_divide(self):
        """Click nút Divide (÷)."""
        self.click(self.BTN_DIVIDE)
    
    def click_equals(self):
        """Click nút Equals (=)."""
        self.click(self.BTN_EQUALS)
    
    def click_operator(self, operator: str):
        """
        Click vào nút operator.
        
        Args:
            operator: Operator cần click (+, -, *, /, =)
        """
        if operator in self.OPERATOR_BUTTONS:
            self.click(self.OPERATOR_BUTTONS[operator])
        else:
            raise ValueError(f"Invalid operator: {operator}")
    
    # ==================== Clear Methods ====================
    
    def click_clear(self):
        """Click nút Clear (C)."""
        self.click(self.BTN_CLEAR)
    
    def click_clear_entry(self):
        """Click nút Clear Entry (CE)."""
        self.click(self.BTN_CLEAR_ENTRY)
    
    def click_backspace(self):
        """Click nút Backspace."""
        self.click(self.BTN_BACKSPACE)
    
    # ==================== Result Methods ====================
    
    def get_result(self) -> str:
        """
        Lấy kết quả từ display.
        
        Returns:
            Kết quả hiển thị (đã loại bỏ "Display is ")
        """
        result_element = self.wait_for_element_visible(self.RESULT_DISPLAY)
        result_text = result_element.text
        
        # Kết quả có dạng "Display is X" hoặc chỉ số
        if result_text.startswith("Display is "):
            return result_text.replace("Display is ", "")
        return result_text
    
    def get_result_as_number(self) -> float:
        """
        Lấy kết quả dạng số.
        
        Returns:
            Kết quả dạng float
        """
        result = self.get_result()
        # Loại bỏ dấu phân cách hàng nghìn nếu có
        result = result.replace(",", "").replace(" ", "")
        # Xử lý dấu trừ đặc biệt
        result = result.replace("−", "-")
        return float(result)
    
    # ==================== Calculation Methods ====================
    
    def add(self, num1: str, num2: str) -> str:
        """
        Thực hiện phép cộng.
        
        Args:
            num1: Số thứ nhất
            num2: Số thứ hai
            
        Returns:
            Kết quả phép tính
        """
        self.click_clear()
        self.enter_number(num1)
        self.click_plus()
        self.enter_number(num2)
        self.click_equals()
        return self.get_result()
    
    def subtract(self, num1: str, num2: str) -> str:
        """
        Thực hiện phép trừ.
        
        Args:
            num1: Số thứ nhất
            num2: Số thứ hai
            
        Returns:
            Kết quả phép tính
        """
        self.click_clear()
        self.enter_number(num1)
        self.click_minus()
        self.enter_number(num2)
        self.click_equals()
        return self.get_result()
    
    def multiply(self, num1: str, num2: str) -> str:
        """
        Thực hiện phép nhân.
        
        Args:
            num1: Số thứ nhất
            num2: Số thứ hai
            
        Returns:
            Kết quả phép tính
        """
        self.click_clear()
        self.enter_number(num1)
        self.click_multiply()
        self.enter_number(num2)
        self.click_equals()
        return self.get_result()
    
    def divide(self, num1: str, num2: str) -> str:
        """
        Thực hiện phép chia.
        
        Args:
            num1: Số thứ nhất
            num2: Số thứ hai
            
        Returns:
            Kết quả phép tính
        """
        self.click_clear()
        self.enter_number(num1)
        self.click_divide()
        self.enter_number(num2)
        self.click_equals()
        return self.get_result()
    
    def calculate(self, expression: str) -> str:
        """
        Thực hiện phép tính từ biểu thức đơn giản.
        Ví dụ: "5+3", "10-4", "6*7", "20/4"
        
        Args:
            expression: Biểu thức toán học đơn giản
            
        Returns:
            Kết quả phép tính
        """
        self.click_clear()
        
        current_number = ""
        for char in expression:
            if char.isdigit() or char == ".":
                current_number += char
            elif char in self.OPERATOR_BUTTONS:
                if current_number:
                    self.enter_number(current_number)
                    current_number = ""
                self.click_operator(char)
            elif char == " ":
                continue
            else:
                raise ValueError(f"Invalid character in expression: {char}")
        
        # Nhập số cuối cùng nếu có
        if current_number:
            self.enter_number(current_number)
        
        self.click_equals()
        return self.get_result()
