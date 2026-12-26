import math
import sys
from pathlib import Path

import cv2

WINDOW = 'the pic'
points = []


def angle_between(corner, first, second):
    """Degrees between the line corner-first and the line corner-second, from 0 to 180."""
    a = math.atan2(first[1] - corner[1], first[0] - corner[0])
    b = math.atan2(second[1] - corner[1], second[0] - corner[0])
    degrees = abs(math.degrees(a - b))
    return round(360 - degrees if degrees > 180 else degrees)


def dcircle(event, x, y, flags, params):
    if event == cv2.EVENT_LBUTTONDOWN:
        cv2.circle(img, (int(x), int(y)), 6, (255, 0, 0), -1)
        if len(points) != 0:
            cv2.arrowedLine(img, tuple(points[0]), (x, y), (255, 0, 0), 3)
        points.append([x, y])
        cv2.imshow(WINDOW, img)
        if len(points) == 3:
            print(show_angle())


def show_angle():
    corner = points[0]
    angle = angle_between(corner, points[1], points[2])
    cv2.putText(img, str(angle), (corner[0] - 40, corner[1] + 40), cv2.FONT_HERSHEY_DUPLEX, 1, (0, 0, 255), 1, cv2.LINE_AA)
    cv2.imshow(WINDOW, img)
    return angle


if __name__ == '__main__':
    picture = sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).with_name('pro.jpeg'))
    img = cv2.imread(picture)
    if img is None:
        sys.exit(f"I can't open {picture} as a picture.")
    cv2.imshow(WINDOW, img)
    cv2.setMouseCallback(WINDOW, dcircle)
    while True:
        key = cv2.waitKey(20) & 0xff
        if key == ord('r'):
            img = cv2.imread(picture)
            points.clear()
            cv2.imshow(WINDOW, img)
        if key == ord('q'):
            break
