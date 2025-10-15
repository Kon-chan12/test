# pip install opencv-python 
# pip install pytesseract

import cv2
import pytesseract

# path ของ Tesseract
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

# โหลดภาพ
image_filename = "image.jpg"
image = cv2.imread(image_filename)

if image is None:
    print(" image.jpg:", image_filename)
else:
    # ปรับขนาดภาพ (ขยาย 2 เท่าเพื่อให้ OCR อ่านง่ายขึ้น)
    scale = 2  # ค่า scale สามารถเปลี่ยนได้ เช่น 1.5, 2, 3
    new_w = int(image.shape[1] * scale)
    new_h = int(image.shape[0] * scale)
    resized_image = cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_CUBIC)

    # แปลงเป็นขาวดำ
    gray_image = cv2.cvtColor(resized_image, cv2.COLOR_BGR2GRAY)

    # อ่านข้อความ (OCR ภาษาไทย)
    text = pytesseract.image_to_string(gray_image, lang="tha")
    print("📜 ข้อความที่อ่านได้:")
    print(text)

    # แสดงภาพหลัง resize
    cv2.imshow("Resized Image", resized_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
