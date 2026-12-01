import cv2

image = cv2.imread('image.png')

if image is None:
    print("Failed to load the image.")
else:
    flipped_horizontal = cv2.flip(image, 1)  # Flip horizontally
    flipped_vertical = cv2.flip(image, 0)  # Flip vertically
    cv2.imshow('Original Image', flipped_vertical)
    cv2.imshow('Flipped Image', flipped_horizontal)
    cv2.imwrite('flipped_image.png', flipped_vertical)
    cv2.waitKey(0)
    cv2.destroyAllWindows()