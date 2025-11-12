"""
import pytesseract
from PIL import ImageGrab
import pyautogui
import time

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"  # Windows için

def find_text_and_click(target_text):
    screenshot = ImageGrab.grab()
    data = pytesseract.image_to_data(screenshot, lang='eng', output_type=pytesseract.Output.DICT)

    for i, text in enumerate(data['text']):
        if target_text.lower() in text.lower():
            x = data['left'][i] + data['width'][i] // 2
            y = data['top'][i] + data['height'][i] // 2
            pyautogui.rightClick(x, y)
            print(f"Yazı bulundu ve tıklandı: {text} ({x}, {y})")
            return True
    print("Yazı bulunamadı.")
    return False

if __name__ == "__main__":
    while True:
        find_text_and_click("and")
        time.sleep(5)

"""

"""
import pyautogui
import time
from PIL import ImageGrab

# Açık yeşil rengin RGB değeri (örnek: #00FF00 -> (0, 255, 0))
TARGET_COLOR = (57, 58, 78)
COLOR_TOLERANCE = 5  # Renk esnekliği, benzer tonlar için

def color_match(c1, c2, tolerance=5):
    return all(abs(c1[i] - c2[i]) <= tolerance for i in range(3))

def find_color_and_right_click(target_color, tolerance=10):
    screenshot = ImageGrab.grab()
    width, height = screenshot.size

    pixels = screenshot.load()

    for y in range(0, height, 5):  # Her 5 pikselde bir kontrol (hız için)
        for x in range(0, width, 5):
            current_color = pixels[x, y]
            if color_match(current_color, target_color, tolerance):
                pyautogui.leftClick(x, y)
                print(f"Açık yeşil tespit edildi ve tıklandı: ({x}, {y})")
                return True
    return False

if __name__ == "__main__":
    pyautogui.FAILSAFE = True
    while True:
        found = find_color_and_right_click(TARGET_COLOR, COLOR_TOLERANCE)
        time.sleep(0.5)

"""


import pyautogui
import time
from PIL import ImageGrab

# Hedef renk (örnek: sandık rengi — RGB)
TARGET_COLOR = (57, 58, 78)
COLOR_TOLERANCE = 5  # Renk toleransı

def color_match(c1, c2, tolerance=5):
    """İki rengin birbirine yeterince yakın olup olmadığını kontrol eder."""
    return all(abs(c1[i] - c2[i]) <= tolerance for i in range(3))

def find_color_and_double_left_click(target_color, tolerance=5):
    """Ekranda hedef renge yakın bir piksel bulur ve 2 kez sol tık yapar."""
    screenshot = ImageGrab.grab()
    width, height = screenshot.size
    pixels = screenshot.load()

    for y in range(0, height, 5):  # Her 5 pikselde bir kontrol (daha hızlı)
        for x in range(0, width, 5):
            current_color = pixels[x, y]
            if color_match(current_color, target_color, tolerance):
                # Önce fareyi konuma getir
                pyautogui.moveTo(x, y, duration=0.1)
                # İlk tıklama
                pyautogui.mouseDown()
                time.sleep(0.1)
                pyautogui.mouseUp()
                time.sleep(0.1)
                # İkinci tıklama
                pyautogui.mouseDown()
                time.sleep(0.1)
                pyautogui.mouseUp()
                print(f"Hedef renk tespit edildi ve 2 kez sol tık yapıldı: ({x}, {y})")
                return True
    return False

if __name__ == "__main__":
    pyautogui.FAILSAFE = True
    while True:
        found = find_color_and_double_left_click(TARGET_COLOR, COLOR_TOLERANCE)
        time.sleep(5)

