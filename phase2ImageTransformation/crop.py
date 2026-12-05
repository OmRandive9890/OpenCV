import cv2

image = cv2.imread('image.png')

if image is not None:
    cropped = image[100:200, 50:150]
    cv2.imshow('Cropped Image', cropped)
    cv2.imwrite('cropped_image.png', cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()