import cv2

image = cv2.imread('image.png')

if image is not None:
    cv2.imshow('Loaded Image', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("failed successfully.")