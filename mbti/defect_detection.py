import cv2

def detect_defects(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    defects = []

    for c in contours:
        area = cv2.contourArea(c)
        if area < 80:
            defects.append("hole_detected")
        elif area > 5000:
            defects.append("extra_material")

    if not defects:
        defects.append("print_ok")

    return list(set(defects))
