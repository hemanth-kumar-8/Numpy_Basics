import cv2 as cv

img = cv.imread('space1.jpg')

cv.imshow('Astronaut', img)

crop = img[100:300, 200:400]
cv.imshow('Cropped Image', crop)

region = img[100:300, 200:400]
region[region > 200] = 255

cv.imshow('region', region)

cv.waitKey(0)