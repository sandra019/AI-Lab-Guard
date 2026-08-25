

def verify_face(student_photo):
    import cv2
    import face_recognition
    import time

    known_image = face_recognition.load_image_file(student_photo)
    known_encoding = face_recognition.face_encodings(known_image)[0]

    cap = cv2.VideoCapture(0)

    start_time = time.time()   # start timer

    while True:

        ret, frame = cap.read()

        rgb_frame = frame[:, :, ::-1]

        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for face_encoding in face_encodings:

            face_distance = face_recognition.face_distance([known_encoding], face_encoding)

            if face_distance[0] < 0.5:
                cap.release()
                cv2.destroyAllWindows()
                return True

        cv2.imshow("Camera", frame)

        # 10 seconds കഴിഞ്ഞാൽ stop
        if time.time() - start_time > 3:
            break

        # ESC press ചെയ്താലും close
        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

    return False