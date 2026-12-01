import cv2

image = cv2.imread('image.png')
if image is None:
    print("Failed to load the image.")
else:
    cv2.circle(image, (150, 150), 50, (255, 0, 0), 5)  # Draw a filled blue circle
    cv2.imshow('Image with Circle', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()