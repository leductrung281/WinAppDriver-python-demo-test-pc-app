"""
WinAppDriver Wrapper - Simple wrapper để kết nối với WinAppDriver.
Sử dụng HTTP requests trực tiếp với format JSON-Wire Protocol.
"""
import json
import urllib.request
import time
from typing import List, Dict, Any, Optional


class WinAppDriverElement:
    """Đại diện cho một UI element."""
    
    def __init__(self, driver: 'WinAppDriver', element_id: str):
        self._driver = driver
        self._id = element_id
    
    @property
    def id(self) -> str:
        return self._id
    
    def click(self):
        """Click vào element."""
        self._driver._execute(f"element/{self._id}/click", method="POST")
    
    def send_keys(self, text: str):
        """Gửi phím/text vào element."""
        self._driver._execute(
            f"element/{self._id}/value",
            method="POST",
            data={"value": list(text)}
        )
    
    def clear(self):
        """Xóa nội dung element."""
        self._driver._execute(f"element/{self._id}/clear", method="POST")
    
    @property
    def text(self) -> str:
        """Lấy text của element."""
        result = self._driver._execute(f"element/{self._id}/text")
        return result.get("value", "")
    
    def get_attribute(self, name: str) -> str:
        """Lấy attribute của element."""
        result = self._driver._execute(f"element/{self._id}/attribute/{name}")
        return result.get("value", "")
    
    def is_displayed(self) -> bool:
        """Kiểm tra element có hiển thị không."""
        result = self._driver._execute(f"element/{self._id}/displayed")
        return result.get("value", False)
    
    def is_enabled(self) -> bool:
        """Kiểm tra element có enabled không."""
        result = self._driver._execute(f"element/{self._id}/enabled")
        return result.get("value", False)


class WinAppDriver:
    """
    Simple WinAppDriver wrapper.
    Sử dụng JSON-Wire Protocol để giao tiếp với WinAppDriver.
    """
    
    def __init__(self, url: str = "http://127.0.0.1:4723"):
        self._url = url
        self._session_id = None
        self._implicit_wait = 0
    
    def start_session(self, capabilities: Dict[str, Any]) -> str:
        """
        Bắt đầu session mới.
        
        Args:
            capabilities: Dict chứa desired capabilities
            
        Returns:
            Session ID
        """
        # Tạo session với format desiredCapabilities
        result = self._request(
            "/session",
            method="POST",
            data={"desiredCapabilities": capabilities}
        )
        
        self._session_id = result.get("sessionId")
        return self._session_id
    
    def quit(self):
        """Đóng session."""
        if self._session_id:
            try:
                self._execute("", method="DELETE")
            except Exception:
                pass
            finally:
                self._session_id = None
    
    def implicitly_wait(self, seconds: float):
        """Set implicit wait time."""
        self._implicit_wait = seconds
        self._execute("timeouts", method="POST", data={"implicit": int(seconds * 1000)})
    
    def find_element(self, by: str, value: str) -> WinAppDriverElement:
        """
        Tìm element.
        
        Args:
            by: Loại locator (name, accessibility id, class name, xpath, ...)
            value: Giá trị locator
            
        Returns:
            WinAppDriverElement
        """
        # Map locator types
        using_map = {
            "name": "name",
            "accessibility id": "accessibility id",
            "class name": "class name",
            "xpath": "xpath",
            "id": "id",
            "tag name": "tag name",
        }
        
        using = using_map.get(by.lower(), by)
        
        result = self._execute(
            "element",
            method="POST",
            data={"using": using, "value": value}
        )
        
        element_id = result.get("value", {}).get("ELEMENT")
        if not element_id:
            # Thử format khác
            element_id = result.get("value", {}).get("element-6066-11e4-a52e-4f735466cecf")
        
        if not element_id:
            raise Exception(f"Element not found: {by}={value}")
        
        return WinAppDriverElement(self, element_id)
    
    def find_elements(self, by: str, value: str) -> List[WinAppDriverElement]:
        """Tìm nhiều elements."""
        using_map = {
            "name": "name",
            "accessibility id": "accessibility id",
            "class name": "class name",
            "xpath": "xpath",
        }
        
        using = using_map.get(by.lower(), by)
        
        result = self._execute(
            "elements",
            method="POST",
            data={"using": using, "value": value}
        )
        
        elements = []
        for elem in result.get("value", []):
            element_id = elem.get("ELEMENT") or elem.get("element-6066-11e4-a52e-4f735466cecf")
            if element_id:
                elements.append(WinAppDriverElement(self, element_id))
        
        return elements
    
    @property
    def title(self) -> str:
        """Lấy title của window."""
        result = self._execute("title")
        return result.get("value", "")
    
    @property
    def current_window_handle(self) -> str:
        """Lấy window handle hiện tại."""
        result = self._execute("window_handle")
        return result.get("value", "")
    
    def save_screenshot(self, filename: str) -> bool:
        """Chụp screenshot và lưu vào file."""
        import base64
        
        result = self._execute("screenshot")
        screenshot_data = result.get("value", "")
        
        if screenshot_data:
            with open(filename, "wb") as f:
                f.write(base64.b64decode(screenshot_data))
            return True
        return False
    
    def maximize_window(self):
        """Maximize window."""
        self._execute("window/maximize", method="POST")
    
    def minimize_window(self):
        """Minimize window."""
        self._execute("window/minimize", method="POST")
    
    def _execute(self, command: str, method: str = "GET", data: dict = None) -> dict:
        """Execute command trên session hiện tại."""
        if not self._session_id:
            raise Exception("No active session")
        
        path = f"/session/{self._session_id}/{command}" if command else f"/session/{self._session_id}"
        return self._request(path, method, data)
    
    def _request(self, path: str, method: str = "GET", data: dict = None) -> dict:
        """Gửi HTTP request đến WinAppDriver."""
        url = f"{self._url}{path}"
        
        if data:
            body = json.dumps(data).encode('utf-8')
        else:
            body = None
        
        req = urllib.request.Request(
            url,
            data=body,
            headers={'Content-Type': 'application/json'} if body else {},
            method=method
        )
        
        try:
            with urllib.request.urlopen(req, timeout=60) as response:
                return json.loads(response.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            error_body = e.read().decode('utf-8')
            raise Exception(f"WinAppDriver error {e.code}: {error_body}")





