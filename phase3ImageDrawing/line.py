import cv2

image = cv2.imread('image.png')

if image is None:
    print("Failed to load the image.")
else:
    print("Image loaded successfully.")
    pt1 = (50, 100)
    pt2 = (200, 300)
    color = (255, 255, 0)  # Green color in BGR
    thickness = 2
    cv2.line(image, pt1, pt2, color, thickness)
    cv2.imshow('Image with Line', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()