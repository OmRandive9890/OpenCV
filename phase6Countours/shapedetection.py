
import cv2

image = cv2.imread("image2.png")

# Check if image is loaded
if image is None:
    print("Error: Image not found!")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Thresholding
_, thresh = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY)

# Finding contours
contours, hierarchy = cv2.findContours(
    thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE
)

for contour in contours:

    # Ignore small contours
    if cv2.contourArea(contour) < 100:
        continue

    # Approximate contour
    aprox = cv2.approxPolyDP(
        contour,
        0.01 * cv2.arcLength(contour, True),
        True
    )

    corners = len(aprox)

    # Identify shape
    if corners == 3:
        shape_name = "Triangle"

    elif corners == 4:
        shape_name = "Quadrilateral"

    elif corners == 5:
        shape_name = "Pentagon"

    elif corners > 5:
        shape_name = "Circle"

    else:
        shape_name = "Unknown Shape"

    # Draw contour
    cv2.drawContours(image, [aprox], -1, (0, 255, 0), 3)

    # Get starting coordinates
    x = aprox.ravel()[0]
    y = aprox.ravel()[1] - 10

    # Display shape name
    cv2.putText(
        image,
        shape_name,
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 0, 0),
        2
    )

cv2.imshow("Contours", image)

cv2.waitKey(0)
cv2.destroyAllWindows()