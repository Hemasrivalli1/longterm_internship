import cv2

# Load Haarcascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Read image (give correct path)
img = cv2.imread('img/face.jpg')   # change to your image path

# Check if image loaded
if img is None:
    print("Image not loaded. Check image path.")
    exit()

# Convert to gray
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Detect faces
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30, 30)
)

# Draw rectangle
for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

# Show image
cv2.imshow("Faces", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
