import cv2

face_cascade = cv2.cascadeclassifier('cv2.data.haarcascades + 'haarcascade_forntalface_default.xml')
model = cv2.face,LBPHFaceRecognizer_create()
model.read('face_model.yml')

name = (1:'valli',2:'hema')

name = cv2.videocapture(0)
while true:
    ret, frame = cam.read()
    gray = cv2.cv2cvtcolor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray,1.1,5)
    for (x,y,w,h) in faces:
        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face,(200,200))
        label, confidence = model.predict(face)
        if confidence > 80 and label in name:
            text = name[label]
        else:
            text = 'unknow'
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),2)
        cv2.putText(frame, text, (x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.9,(255,0,255),2)
    cv2.imshow('frame_window',frame)
    if cv2.waitkey(1) & 0xFF == ord('q'):
        break
cam.release()
cv2.destryAllWindows()
