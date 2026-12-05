import cv2

image = cv2.imread('image.png', cv2.IMREAD_GRAYSCALE)

edges = cv2.Canny(image, 50, 150)  #(50, 150) are the lower and upper thresholds for edge detection

cv2.imshow('Original Image', image)
cv2.imshow('Canny Edges', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()