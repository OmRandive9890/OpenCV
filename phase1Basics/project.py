import cv2

image = cv2.imread("image.png")
if image is not None:
    cv2.imshow('Loaded Image', image)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cv2.imshow('Grayscale Image', gray)
    success = cv2.imwrite('saved.png', gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()