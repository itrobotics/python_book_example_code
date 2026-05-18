# mypackage/__init__.py
# 套件初始化檔案：匯出套件的公開介面
from .calculator import add, sub, mul, div
from .converter import celsius_to_fahrenheit, fahrenheit_to_celsius

__version__ = "1.0.0"
__all__ = ["add", "sub", "mul", "div",
           "celsius_to_fahrenheit", "fahrenheit_to_celsius"]
