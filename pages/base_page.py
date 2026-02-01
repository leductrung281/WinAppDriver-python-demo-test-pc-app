"""
Base Page - Class cơ sở cho tất cả Page Objects.
Cung cấp các phương thức chung để tương tác với UI elements.
"""
from typing import List, Tuple
import time

from utils.winappdriver import WinAppDriver, WinAppDriverElement
from config.config import EXPLICIT_WAIT, SCREENSHOTS_DIR


class BasePage:
    """Base class cho tất cả Page Objects."""
    
    def __init__(self, driver: WinAppDriver):
        """
        Khởi tạo BasePage.
        
        Args:
            driver: WinAppDriver instance
        """
        self.driver = driver
        self._default_timeout = EXPLICIT_WAIT
    
    # ==================== Find Element Methods ====================
    
    def find_element(self, locator: Tuple[str, str]) -> WinAppDriverElement:
        """
        Tìm một element trên UI.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            
        Returns:
            WinAppDriverElement tìm được
        """
        by, value = locator
        return self.driver.find_element(by, value)
    
    def find_elements(self, locator: Tuple[str, str]) -> List[WinAppDriverElement]:
        """
        Tìm nhiều elements trên UI.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            
        Returns:
            List các WinAppDriverElement tìm được
        """
        by, value = locator
        return self.driver.find_elements(by, value)
    
    def find_element_by_name(self, name: str) -> WinAppDriverElement:
        """Tìm element theo Name property."""
        return self.driver.find_element("name", name)
    
    def find_element_by_automation_id(self, automation_id: str) -> WinAppDriverElement:
        """Tìm element theo AutomationId."""
        return self.driver.find_element("accessibility id", automation_id)
    
    def find_element_by_class_name(self, class_name: str) -> WinAppDriverElement:
        """Tìm element theo ClassName."""
        return self.driver.find_element("class name", class_name)
    
    def find_element_by_xpath(self, xpath: str) -> WinAppDriverElement:
        """Tìm element theo XPath."""
        return self.driver.find_element("xpath", xpath)
    
    # ==================== Wait Methods ====================
    
    def wait_for_element_visible(
        self, 
        locator: Tuple[str, str], 
        timeout: int = None
    ) -> WinAppDriverElement:
        """
        Đợi cho element hiển thị.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            timeout: Thời gian chờ tối đa (giây)
            
        Returns:
            WinAppDriverElement khi đã visible
        """
        timeout = timeout or self._default_timeout
        by, value = locator
        
        end_time = time.time() + timeout
        last_exception = None
        
        while time.time() < end_time:
            try:
                element = self.driver.find_element(by, value)
                if element.is_displayed():
                    return element
            except Exception as e:
                last_exception = e
            time.sleep(0.5)
        
        raise Exception(f"Element not visible after {timeout}s: {locator}. Last error: {last_exception}")
    
    def wait_for_element_clickable(
        self, 
        locator: Tuple[str, str], 
        timeout: int = None
    ) -> WinAppDriverElement:
        """
        Đợi cho element có thể click được.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            timeout: Thời gian chờ tối đa (giây)
            
        Returns:
            WinAppDriverElement khi đã clickable
        """
        timeout = timeout or self._default_timeout
        by, value = locator
        
        end_time = time.time() + timeout
        last_exception = None
        
        while time.time() < end_time:
            try:
                element = self.driver.find_element(by, value)
                if element.is_displayed() and element.is_enabled():
                    return element
            except Exception as e:
                last_exception = e
            time.sleep(0.5)
        
        raise Exception(f"Element not clickable after {timeout}s: {locator}. Last error: {last_exception}")
    
    def wait_for_element_present(
        self, 
        locator: Tuple[str, str], 
        timeout: int = None
    ) -> WinAppDriverElement:
        """
        Đợi cho element xuất hiện trong DOM.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            timeout: Thời gian chờ tối đa (giây)
            
        Returns:
            WinAppDriverElement khi đã present
        """
        timeout = timeout or self._default_timeout
        by, value = locator
        
        end_time = time.time() + timeout
        last_exception = None
        
        while time.time() < end_time:
            try:
                return self.driver.find_element(by, value)
            except Exception as e:
                last_exception = e
            time.sleep(0.5)
        
        raise Exception(f"Element not present after {timeout}s: {locator}. Last error: {last_exception}")
    
    # ==================== Action Methods ====================
    
    def click(self, locator: Tuple[str, str]):
        """
        Click vào element.
        
        Args:
            locator: Tuple (by_type, "locator_value")
        """
        element = self.wait_for_element_clickable(locator)
        element.click()
    
    def click_element(self, element: WinAppDriverElement):
        """
        Click vào element đã có sẵn.
        
        Args:
            element: WinAppDriverElement để click
        """
        element.click()
    
    def send_keys(self, locator: Tuple[str, str], text: str):
        """
        Nhập text vào element.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            text: Text cần nhập
        """
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator: Tuple[str, str]) -> str:
        """
        Lấy text của element.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            
        Returns:
            Text của element
        """
        element = self.wait_for_element_visible(locator)
        return element.text
    
    def get_attribute(self, locator: Tuple[str, str], attribute: str) -> str:
        """
        Lấy attribute của element.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            attribute: Tên attribute cần lấy
            
        Returns:
            Giá trị của attribute
        """
        element = self.find_element(locator)
        return element.get_attribute(attribute)
    
    # ==================== Verification Methods ====================
    
    def is_element_displayed(self, locator: Tuple[str, str]) -> bool:
        """
        Kiểm tra element có hiển thị không.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            
        Returns:
            True nếu element hiển thị
        """
        try:
            element = self.find_element(locator)
            return element.is_displayed()
        except Exception:
            return False
    
    def is_element_enabled(self, locator: Tuple[str, str]) -> bool:
        """
        Kiểm tra element có enabled không.
        
        Args:
            locator: Tuple (by_type, "locator_value")
            
        Returns:
            True nếu element enabled
        """
        try:
            element = self.find_element(locator)
            return element.is_enabled()
        except Exception:
            return False
    
    # ==================== Screenshot Methods ====================
    
    def take_screenshot(self, filename: str) -> str:
        """
        Chụp screenshot.
        
        Args:
            filename: Tên file (không cần extension)
            
        Returns:
            Đường dẫn đến file screenshot
        """
        filepath = SCREENSHOTS_DIR / f"{filename}.png"
        self.driver.save_screenshot(str(filepath))
        return str(filepath)
    
    # ==================== Window Methods ====================
    
    def get_window_handle(self) -> str:
        """Lấy window handle hiện tại."""
        return self.driver.current_window_handle
    
    def get_window_title(self) -> str:
        """Lấy title của window hiện tại."""
        return self.driver.title
    
    def maximize_window(self):
        """Maximize window."""
        self.driver.maximize_window()
    
    def minimize_window(self):
        """Minimize window."""
        self.driver.minimize_window()
