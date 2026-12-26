import cv2
print(cv2.__version__)

image_small = cv2.imread('images.jfif')

cv2.namedWindow('Loaded Image',cv2.WINDOW_NORMAL)

cv2.resizeWindow('Loaded Image', 200, 200)

cv2.imshow('Loaded Image', image_small)

cv2.waitKey(0)

image_medium = cv2.imread('images (1).jfif')

cv2.namedWindow('Loaded Image',cv2.WINDOW_NORMAL)

cv2.resizeWindow('Loaded Image', 400, 400)

cv2.imshow('Loaded Image', image_medium)

cv2.waitKey(0)

image_large = cv2.imread('images (2).jfif')

cv2.namedWindow('Loaded Image',cv2.WINDOW_NORMAL)

cv2.resizeWindow('Loaded Image', 600, 600)

cv2.imshow('Loaded Image', image_large)

cv2.waitKey(0)

cv2.destroyAllWindows()

print(f"Image Dimensions: {image_small.shape}")

print(f"Image Dimensions: {image_medium.shape}")

print(f"Image Dimensions: {image_large.shape}")