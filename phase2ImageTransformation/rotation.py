import cv2

image = cv2.imread("image.jpg")

(h, w) = image.shape[:2]

# Find image center
center = (w // 2, h // 2)

# Create rotation matrix
M = cv2.getRotationMatrix2D(center, 90, 1.0)

# Apply rotation
rotated = cv2.warpAffine(image, M, (w, h))

cv2.imshow("Original", image)
cv2.imshow("Rotated", rotated)

cv2.waitKey(0)
cv2.destroyAllWindows()