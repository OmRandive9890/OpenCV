import cv2

image = cv2.imread('image.png')

if image is None:
    print("Image not found")
else:
    print("Image loaded")
    resized = cv2.resize(image, (300, 300))  # (new _width, new_height)

    cv2.imshow('Original Image', image)
    cv2.imshow('Resized Image', resized)

    cv2.imwrite('resized_image.png', resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()