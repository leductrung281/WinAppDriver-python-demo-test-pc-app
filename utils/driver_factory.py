"""
Driver Factory - Quản lý việc tạo và đóng WinAppDriver session.
"""
from utils.winappdriver import WinAppDriver

from config.config import (
    WINAPPDRIVER_URL,
    IMPLICIT_WAIT,
    CALCULATOR_CAPS,
    get_desktop_app_caps,
    get_attach_app_caps,
)


class DriverFactory:
    """Factory class để tạo và quản lý WinAppDriver sessions."""
    
    _driver: WinAppDriver = None
    
    @classmethod
    def create_driver(cls, desired_caps: dict = None) -> WinAppDriver:
        """
        Tạo một WinAppDriver session mới.
        
        Args:
            desired_caps: Desired capabilities cho ứng dụng.
                          Nếu None, sẽ dùng CALCULATOR_CAPS mặc định.
                          
        Returns:
            WinAppDriver instance
        """
        if desired_caps is None:
            desired_caps = CALCULATOR_CAPS
        
        # Chuẩn bị capabilities (bỏ prefix appium:)
        caps = {}
        for key, value in desired_caps.items():
            clean_key = key.replace("appium:", "") if key.startswith("appium:") else key
            caps[clean_key] = value
        
        # Tạo WinAppDriver instance
        cls._driver = WinAppDriver(WINAPPDRIVER_URL)
        cls._driver.start_session(caps)
        cls._driver.implicitly_wait(IMPLICIT_WAIT)
        
        return cls._driver
    
    @classmethod
    def create_calculator_driver(cls) -> WinAppDriver:
        """Tạo driver cho ứng dụng Calculator."""
        return cls.create_driver(CALCULATOR_CAPS)
    
    @classmethod
    def create_app_driver(cls, app_path: str) -> WinAppDriver:
        """
        Tạo driver cho ứng dụng desktop bất kỳ.
        
        Args:
            app_path: Đường dẫn đến file .exe
            
        Returns:
            WinAppDriver instance
        """
        caps = get_desktop_app_caps(app_path)
        return cls.create_driver(caps)
    
    @classmethod
    def create_desktop_session(cls) -> WinAppDriver:
        """
        Tạo session Desktop Root để tìm và attach vào ứng dụng đang chạy.
        
        Returns:
            WinAppDriver instance cho Desktop Root
        """
        caps = get_attach_app_caps()
        return cls.create_driver(caps)
    
    @classmethod
    def get_driver(cls) -> WinAppDriver:
        """Lấy driver hiện tại."""
        return cls._driver
    
    @classmethod
    def quit_driver(cls):
        """Đóng driver và kết thúc session."""
        if cls._driver:
            try:
                cls._driver.quit()
            except Exception:
                pass
            finally:
                cls._driver = None
