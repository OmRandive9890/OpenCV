import cv2

image = cv2.imread('image.png')

if image is not None:
    success = cv2.imwrite('saved_image.png', image)
    if success:
        print("Image saved successfully.")
    else:
        print("Failed to save the image.")
else:
    print("Failed to load the image.")