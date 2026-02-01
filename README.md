# 🖥️ PC App Automation Test với WinAppDriver

Project automation test cho các ứng dụng Windows desktop sử dụng **WinAppDriver** và **Python**.

## 📋 Mục lục

- [Yêu cầu hệ thống](#-yêu-cầu-hệ-thống)
- [Cài đặt WinAppDriver](#-cài-đặt-winappdriver)
- [Setup Project](#-setup-project)
- [Cấu trúc Project](#-cấu-trúc-project)
- [Chạy Tests](#-chạy-tests)
- [Viết Test mới](#-viết-test-mới)
- [Troubleshooting](#-troubleshooting)

## 💻 Yêu cầu hệ thống

- **Windows 10/11** (build 1607+)
- **Python 3.8+**
- **Developer Mode** được bật trên Windows
- **WinAppDriver** đã cài đặt

## 🔧 Cài đặt WinAppDriver

### Bước 1: Bật Developer Mode

1. Mở **Settings** → **Privacy & Security** → **For developers**
2. Bật **Developer Mode**

### Bước 2: Tải và cài đặt WinAppDriver

1. Tải WinAppDriver từ: https://github.com/microsoft/WinAppDriver/releases
2. Chạy file installer `WindowsApplicationDriver_x.x.x.msi`
3. Cài đặt vào đường dẫn mặc định: `C:\Program Files\Windows Application Driver`

### Bước 3: Khởi chạy WinAppDriver

```powershell
# Chạy với quyền Administrator
cd "C:\Program Files\Windows Application Driver"
.\WinAppDriver.exe
```

WinAppDriver sẽ chạy ở địa chỉ: `http://127.0.0.1:4723`

## 🚀 Setup Project

### 1. Clone hoặc tạo virtual environment

```powershell
# Di chuyển vào thư mục project
cd demo-test-pc-app

# Tạo virtual environment
python -m venv venv

# Kích hoạt virtual environment
.\venv\Scripts\Activate.ps1
```

### 2. Cài đặt dependencies

```powershell
pip install -r requirements.txt
```

## 📁 Cấu trúc Project

```
demo-test-pc-app/
├── config/
│   ├── __init__.py
│   └── config.py           # Cấu hình WinAppDriver, timeouts, capabilities
├── pages/
│   ├── __init__.py
│   ├── base_page.py        # Base class cho Page Objects
│   └── calculator_page.py  # Page Object cho Calculator app
├── tests/
│   ├── __init__.py
│   ├── conftest.py         # Pytest fixtures và hooks
│   └── test_calculator.py  # Test cases cho Calculator
├── utils/
│   ├── __init__.py
│   └── driver_factory.py   # Factory tạo WinAppDriver sessions
├── reports/                 # Test reports (auto-generated)
├── screenshots/            # Screenshots khi test fail (auto-generated)
├── pytest.ini              # Pytest configuration
├── requirements.txt        # Python dependencies
├── .gitignore
└── README.md
```

## ▶️ Chạy Tests

### Đảm bảo WinAppDriver đang chạy

```powershell
# Mở terminal mới với quyền Admin
cd "C:\Program Files\Windows Application Driver"
.\WinAppDriver.exe
```

### Chạy tất cả tests

```powershell
pytest
```

### Chạy tests với report HTML

```powershell
pytest --html=reports/report.html --self-contained-html
```

### Chạy smoke tests

```powershell
pytest -m smoke
```

### Chạy regression tests

```powershell
pytest -m regression
```

### Chạy tests cụ thể

```powershell
# Chạy một file test
pytest tests/test_calculator.py

# Chạy một class test
pytest tests/test_calculator.py::TestCalculatorBasicOperations

# Chạy một test method
pytest tests/test_calculator.py::TestCalculatorBasicOperations::test_addition
```

### Chạy tests parallel

```powershell
pytest -n auto  # Sử dụng tất cả CPU cores
pytest -n 4     # Sử dụng 4 workers
```

## ✍️ Viết Test mới

### 1. Tạo Page Object mới

```python
# pages/notepad_page.py
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class NotepadPage(BasePage):
    # Locators
    TEXT_EDITOR = (By.CLASS_NAME, "Edit")
    MENU_FILE = (By.NAME, "File")
    
    def type_text(self, text: str):
        """Nhập text vào Notepad."""
        editor = self.find_element(self.TEXT_EDITOR)
        editor.send_keys(text)
    
    def get_text(self) -> str:
        """Lấy text từ Notepad."""
        editor = self.find_element(self.TEXT_EDITOR)
        return editor.text
```

### 2. Thêm fixture trong conftest.py

```python
@pytest.fixture(scope="function")
def notepad_driver():
    """Fixture cho Notepad app."""
    caps = {
        "platformName": "Windows",
        "appium:automationName": "Windows",
        "appium:app": "C:\\Windows\\System32\\notepad.exe",
        "appium:deviceName": "WindowsPC",
    }
    driver = DriverFactory.create_driver(caps)
    yield driver
    DriverFactory.quit_driver()

@pytest.fixture(scope="function")
def notepad_page(notepad_driver):
    return NotepadPage(notepad_driver)
```

### 3. Viết test cases

```python
# tests/test_notepad.py
import pytest
from pages.notepad_page import NotepadPage

class TestNotepad:
    
    @pytest.mark.smoke
    def test_type_text(self, notepad_page: NotepadPage):
        """Test nhập text vào Notepad."""
        notepad_page.type_text("Hello WinAppDriver!")
        # Verification...
```

## 🔍 Inspect UI Elements

### Sử dụng Inspect.exe

1. Mở **Inspect.exe** từ Windows SDK:
   ```
   C:\Program Files (x86)\Windows Kits\10\bin\<version>\x64\inspect.exe
   ```

2. Di chuột qua element cần inspect để xem properties:
   - **AutomationId** → Dùng với `By.ACCESSIBILITY_ID`
   - **Name** → Dùng với `By.NAME`
   - **ClassName** → Dùng với `By.CLASS_NAME`

### Locator Strategies

```python
from selenium.webdriver.common.by import By

# Ưu tiên sử dụng theo thứ tự sau:
element = driver.find_element(By.ACCESSIBILITY_ID, "btnSubmit")   # Tốt nhất
element = driver.find_element(By.NAME, "Submit")                  # Tốt
element = driver.find_element(By.CLASS_NAME, "Button")            # Chấp nhận
element = driver.find_element(By.XPATH, "//Button[@Name='Submit']") # Backup
```

## 🐛 Troubleshooting

### Lỗi "Failed to locate opened application window"

```
Nguyên nhân: Ứng dụng chưa mở hoặc không tìm thấy window.
Giải pháp:
1. Kiểm tra app path trong desired capabilities
2. Thêm time.sleep() sau khi khởi chạy app
3. Sử dụng Desktop session để tìm window handle
```

### Lỗi "Could not start a new session"

```
Nguyên nhân: WinAppDriver chưa chạy hoặc cổng bị chiếm.
Giải pháp:
1. Kiểm tra WinAppDriver đang chạy
2. Kiểm tra cổng 4723 có bị chiếm không
3. Chạy WinAppDriver với quyền Administrator
```

### Lỗi "Element not found"

```
Nguyên nhân: Locator không đúng hoặc element chưa load.
Giải pháp:
1. Kiểm tra lại locator với Inspect.exe
2. Tăng implicit wait hoặc dùng explicit wait
3. Kiểm tra element có visible không
```

### Lỗi "Access denied"

```
Nguyên nhân: Developer Mode chưa bật.
Giải pháp:
1. Settings → Privacy & Security → For developers
2. Bật Developer Mode
3. Restart máy nếu cần
```

## 📚 Tài liệu tham khảo

- [WinAppDriver GitHub](https://github.com/microsoft/WinAppDriver)
- [Appium Python Client](https://github.com/appium/python-client)
- [UI Automation](https://docs.microsoft.com/en-us/windows/win32/winauto/entry-uiauto-win32)
- [Pytest Documentation](https://docs.pytest.org/)

## 📝 License

MIT License





