import cv2

def cemera_project():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Camera not not detected")
        return
    print("press 'c' ti capture a photo | press 'q' for quit")

    while True:
        ret, Frame = cap.read()
        if not ret:
            print("Failed to grap fram")
            break
        #show video
        cv2.imshow("live camera", Frame)

        key = cv2.waitKey(1)
        if key == ord('c'): #capture image
            cv2.imwrite("captured_image.jpg", Frame)
        elif key == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()

cemera_project()