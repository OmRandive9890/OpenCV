import cv2

image = cv2.imread("image.png")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, thresh = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY)
# above _ is retval which gives the threshold value used, but we don't need it here, so we use _ to ignore it.

#finding countours
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

cv2.drawContours(image, contours, 0, (0, 255, 0), 3)

cv2.imshow("Countours", image)
cv2.waitKey(0)
cv2.destroyAllWindows()