import cv2

image = cv2.imread('image.png')
if image is not None:
    pt1 = (50, 100)  # Top-left corner
    pt2 = (200, 300)  # Bottom-right corner
    color = (0, 255, 0)  # Green color in BGR
    thickness = 2
    cv2.rectangle(image, pt1, pt2, color, thickness)
    cv2.imshow('Image with Rectangle', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 