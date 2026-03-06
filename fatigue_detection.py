import cv2

# Load face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Load eye detection model
eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_eye.xml"
)

# Open webcam
cap = cv2.VideoCapture(0)

eye_counter = 0

while True:

    ret, frame = cap.read()

    if not ret:
        print("Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    largest_face = None
    max_area = 0

    # Detect the largest face (driver)
    for (x, y, w, h) in faces:

        area = w * h

        if area > max_area:
            max_area = area
            largest_face = (x, y, w, h)

    if largest_face is not None:

        x, y, w, h = largest_face

        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

        cv2.putText(frame,
                    "Driver Detected",
                    (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0,255,0),
                    2)

        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        # Improved eye detection
        eyes = eye_cascade.detectMultiScale(
            roi_gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(25,25)
        )

        # Draw rectangles around eyes
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(
                roi_color,
                (ex, ey),
                (ex+ew, ey+eh),
                (255,0,0),
                2
            )

        # If eyes are not detected
        if len(eyes) == 0:
            eye_counter += 1
        else:
            eye_counter = 0

    # Default driver status
    status = "ACTIVE"

    # If eyes closed for long time
    if eye_counter > 35:

        status = "DROWSY"

        cv2.putText(frame,
                    "DROWSINESS ALERT!",
                    (100,100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,0,255),
                    3)

    # Save driver status to file
    with open("driver_status.txt", "w") as f:
        f.write(status)

    # Display driver status
    cv2.putText(frame,
                "Driver Status: " + status,
                (50,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,255),
                2)

    # Monitoring message
    cv2.putText(frame,
                "Driver Monitoring Active",
                (50,450),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0,255,0),
                2)

    cv2.imshow("SafeDrive AI Camera", frame)

    # Exit when pressing q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()