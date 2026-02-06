import cv2

cam = cv2.VideoCapture(0)#0 default camera
                         #1 external camera

while True:
    ret, frame = cam.read() #ret- return (compulsary)

    if not ret:
        print("Failed to grab frame")
        break
    
    cv2.putText(frame,"LIVE CAMERA",
            (50, 300),         
    cv2.FONT_HERSHEY_SIMPLEX,  
    1,                      
    (0, 255, 255),         
    2,                     
    cv2.LINE_AA             
)


    cv2.imshow('camera',frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
       break
cam.release()
cv2.destroyAllWindows()
