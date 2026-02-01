"""
Test cases cho Windows Calculator app.
Đây là sample test để demo automation với WinAppDriver.
"""
import pytest

from pages.calculator_page import CalculatorPage


class TestCalculatorBasicOperations:
    """Test các phép tính cơ bản của Calculator."""
    
    @pytest.mark.smoke
    def test_addition(self, calculator_page: CalculatorPage):
        """
        Test phép cộng: 5 + 3 = 8
        """
        result = calculator_page.add("5", "3")
        assert result == "8", f"Expected 8, but got {result}"
    
    @pytest.mark.smoke
    def test_subtraction(self, calculator_page: CalculatorPage):
        """
        Test phép trừ: 10 - 4 = 6
        """
        result = calculator_page.subtract("10", "4")
        assert result == "6", f"Expected 6, but got {result}"
    
    @pytest.mark.smoke
    def test_multiplication(self, calculator_page: CalculatorPage):
        """
        Test phép nhân: 6 × 7 = 42
        """
        result = calculator_page.multiply("6", "7")
        assert result == "42", f"Expected 42, but got {result}"
    
    @pytest.mark.smoke
    def test_division(self, calculator_page: CalculatorPage):
        """
        Test phép chia: 20 ÷ 4 = 5
        """
        result = calculator_page.divide("20", "4")
        assert result == "5", f"Expected 5, but got {result}"
    
    @pytest.mark.regression
    def test_addition_with_decimals(self, calculator_page: CalculatorPage):
        """
        Test phép cộng với số thập phân: 3.5 + 2.5 = 6
        """
        result = calculator_page.add("3.5", "2.5")
        assert result == "6", f"Expected 6, but got {result}"
    
    @pytest.mark.regression
    def test_division_with_decimal_result(self, calculator_page: CalculatorPage):
        """
        Test phép chia có kết quả thập phân: 10 ÷ 4 = 2.5
        """
        result = calculator_page.divide("10", "4")
        assert result == "2.5", f"Expected 2.5, but got {result}"


class TestCalculatorClearFunctions:
    """Test các chức năng Clear của Calculator."""
    
    @pytest.mark.smoke
    def test_clear_button(self, calculator_page: CalculatorPage):
        """
        Test nút Clear (C) - xóa toàn bộ.
        """
        # Nhập số
        calculator_page.enter_number("12345")
        
        # Clear
        calculator_page.click_clear()
        
        # Kiểm tra kết quả về 0
        result = calculator_page.get_result()
        assert result == "0", f"Expected 0 after clear, but got {result}"
    
    @pytest.mark.regression
    def test_clear_entry_button(self, calculator_page: CalculatorPage):
        """
        Test nút Clear Entry (CE) - xóa số đang nhập.
        """
        calculator_page.click_clear()
        
        # Nhập 5 + 3
        calculator_page.enter_number("5")
        calculator_page.click_plus()
        calculator_page.enter_number("3")
        
        # Clear Entry (chỉ xóa số 3)
        calculator_page.click_clear_entry()
        
        # Nhập số mới và tính
        calculator_page.enter_number("7")
        calculator_page.click_equals()
        
        # Kết quả phải là 5 + 7 = 12
        result = calculator_page.get_result()
        assert result == "12", f"Expected 12, but got {result}"
    
    @pytest.mark.regression
    def test_backspace_button(self, calculator_page: CalculatorPage):
        """
        Test nút Backspace - xóa chữ số cuối.
        """
        calculator_page.click_clear()
        
        # Nhập 123
        calculator_page.enter_number("123")
        
        # Backspace (xóa số 3)
        calculator_page.click_backspace()
        
        # Kết quả phải là 12
        result = calculator_page.get_result()
        assert result == "12", f"Expected 12, but got {result}"


class TestCalculatorComplexOperations:
    """Test các phép tính phức tạp hơn."""
    
    @pytest.mark.regression
    def test_multiple_operations(self, calculator_page: CalculatorPage):
        """
        Test nhiều phép tính liên tiếp: 5 + 3 - 2 = 6
        """
        calculator_page.click_clear()
        
        calculator_page.enter_number("5")
        calculator_page.click_plus()
        calculator_page.enter_number("3")
        calculator_page.click_minus()
        calculator_page.enter_number("2")
        calculator_page.click_equals()
        
        result = calculator_page.get_result()
        # Calculator Windows tính theo thứ tự: (5+3) - 2 = 6
        assert result == "6", f"Expected 6, but got {result}"
    
    @pytest.mark.regression
    def test_large_numbers(self, calculator_page: CalculatorPage):
        """
        Test với số lớn: 999999 + 1 = 1000000
        """
        result = calculator_page.add("999999", "1")
        # Kết quả có thể có dấu phân cách: "1,000,000"
        result_number = calculator_page.get_result_as_number()
        assert result_number == 1000000, f"Expected 1000000, but got {result_number}"
    
    @pytest.mark.regression
    def test_negative_result(self, calculator_page: CalculatorPage):
        """
        Test kết quả âm: 5 - 10 = -5
        """
        result = calculator_page.subtract("5", "10")
        # Kết quả có thể là "-5" hoặc "−5" (dấu trừ khác)
        result_number = calculator_page.get_result_as_number()
        assert result_number == -5, f"Expected -5, but got {result_number}"


class TestCalculatorUIElements:
    """Test kiểm tra UI elements của Calculator."""
    
    @pytest.mark.smoke
    def test_calculator_opens(self, calculator_page: CalculatorPage):
        """
        Test ứng dụng Calculator mở thành công.
        """
        # Kiểm tra có thể lấy được kết quả (Calculator đã mở)
        result = calculator_page.get_result()
        assert result is not None, "Calculator did not open properly"
    
    @pytest.mark.smoke
    def test_number_buttons_displayed(self, calculator_page: CalculatorPage):
        """
        Test các nút số hiển thị.
        """
        # Kiểm tra nút số 1 hiển thị
        assert calculator_page.is_element_displayed(
            calculator_page.BTN_ONE
        ), "Button 1 is not displayed"
        
        # Kiểm tra nút số 5 hiển thị
        assert calculator_page.is_element_displayed(
            calculator_page.BTN_FIVE
        ), "Button 5 is not displayed"
        
        # Kiểm tra nút số 9 hiển thị
        assert calculator_page.is_element_displayed(
            calculator_page.BTN_NINE
        ), "Button 9 is not displayed"
    
    @pytest.mark.smoke
    def test_operator_buttons_displayed(self, calculator_page: CalculatorPage):
        """
        Test các nút operator hiển thị.
        """
        assert calculator_page.is_element_displayed(
            calculator_page.BTN_PLUS
        ), "Plus button is not displayed"
        
        assert calculator_page.is_element_displayed(
            calculator_page.BTN_MINUS
        ), "Minus button is not displayed"
        
        assert calculator_page.is_element_displayed(
            calculator_page.BTN_EQUALS
        ), "Equals button is not displayed"


# ==================== Parametrized Tests ====================

class TestCalculatorParametrized:
    """Test với nhiều bộ dữ liệu khác nhau."""
    
    @pytest.mark.regression
    @pytest.mark.parametrize("num1,num2,expected", [
        ("1", "1", "2"),
        ("10", "20", "30"),
        ("100", "200", "300"),
        ("0", "0", "0"),
        ("999", "1", "1,000"),
    ])
    def test_addition_parametrized(
        self, 
        calculator_page: CalculatorPage, 
        num1: str, 
        num2: str, 
        expected: str
    ):
        """
        Test phép cộng với nhiều bộ dữ liệu.
        """
        result = calculator_page.add(num1, num2)
        assert result == expected, f"Expected {expected}, but got {result}"
    
    @pytest.mark.regression
    @pytest.mark.parametrize("num1,num2,expected_number", [
        ("10", "5", 2.0),
        ("100", "4", 25.0),
        ("7", "2", 3.5),
        ("1", "3", 0.3333333333333333),
    ])
    def test_division_parametrized(
        self, 
        calculator_page: CalculatorPage, 
        num1: str, 
        num2: str, 
        expected_number: float
    ):
        """
        Test phép chia với nhiều bộ dữ liệu.
        """
        calculator_page.divide(num1, num2)
        result_number = calculator_page.get_result_as_number()
        
        # So sánh với độ chính xác nhất định
        assert abs(result_number - expected_number) < 0.0001, \
            f"Expected {expected_number}, but got {result_number}"




