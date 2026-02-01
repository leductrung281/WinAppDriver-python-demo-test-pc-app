"""
Configuration settings for WinAppDriver automation tests.
"""
import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
REPORTS_DIR = PROJECT_ROOT / "reports"
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"

# WinAppDriver settings
WINAPPDRIVER_URL = "http://127.0.0.1:4723"

# Default timeouts (seconds)
IMPLICIT_WAIT = 10
EXPLICIT_WAIT = 30
PAGE_LOAD_TIMEOUT = 60

# Desired Capabilities mẫu cho Calculator app (Windows 11/10)
CALCULATOR_CAPS = {
    "platformName": "Windows",
    "appium:automationName": "Windows",
    "appium:app": "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App",
    "appium:deviceName": "WindowsPC",
}

# Desired Capabilities cho ứng dụng desktop khác (dùng đường dẫn file .exe)
def get_desktop_app_caps(app_path: str) -> dict:
    """
    Tạo desired capabilities cho ứng dụng desktop.
    
    Args:
        app_path: Đường dẫn đến file .exe của ứng dụng
        
    Returns:
        Dictionary chứa desired capabilities
    """
    return {
        "platformName": "Windows",
        "appium:automationName": "Windows",
        "appium:app": app_path,
        "appium:deviceName": "WindowsPC",
    }

# Desired Capabilities để attach vào ứng dụng đang chạy
def get_attach_app_caps(app_top_level_window: str = None) -> dict:
    """
    Tạo desired capabilities để attach vào cửa sổ Desktop (Root).
    Dùng khi cần tương tác với ứng dụng đã mở sẵn.
    
    Args:
        app_top_level_window: Window handle của ứng dụng (hex string)
        
    Returns:
        Dictionary chứa desired capabilities
    """
    caps = {
        "platformName": "Windows",
        "appium:automationName": "Windows",
        "appium:app": "Root",
        "appium:deviceName": "WindowsPC",
    }
    
    if app_top_level_window:
        caps["appium:appTopLevelWindow"] = app_top_level_window
        
    return caps


# Tạo thư mục reports và screenshots nếu chưa tồn tại
REPORTS_DIR.mkdir(exist_ok=True)
SCREENSHOTS_DIR.mkdir(exist_ok=True)





