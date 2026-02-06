import cv2
img =cv2.imread('img/laptop.jpg',0)
cv2.imshow('window namw',img)

cv2.imwrite('img/laptop.jpg',img)#imwrite is to save the image

cv2.waitkey(0)
cv2.destoryAllWindows()
