import cv2
img =cv2.imread('img/panda.jpg',0)
cv2.imshow('window namw',img)

cv2.line(img,(50,70),(200,50),(255,0,0),5)
cv2.rectangle(img,(20,20),(300,300),(255,0,0),2)
cv2.circle(img,(20,20),40,(0,0,255),-1)
cv2.putText(img,"THIS IS PANDA",# text
            (50, 300),          # position (x, y)
    cv2.FONT_HERSHEY_SIMPLEX,  # font
    1,                      # font size
    (0, 255, 255),          # color (Yellow)
    2,                      # thickness
    cv2.LINE_AA             # line type
)
#6 parameters
#1 image, start point, endpoint, colour, thickness or line_type
cv2.imshow('windows2',img)
cv2.imwrite('img/new_img.jpg',img)#imwrite is to save the image

cv2.waitKey(0)
cv2.destoryAllWindows()
