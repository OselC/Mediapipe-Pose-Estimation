import cv2
import mediapipe as mp
import time
import PoseModule as pm

cap = cv2.VideoCapture('Pose Videos/Dancing.mp4')
pTime = 0
detector = pm.poseDetector()

while True:
    success, img = cap.read()
    img = detector.findPose(img)
    lmList = detector.findPosition(img)
    # right elbow check
    # if len(lmList) != 0:
    #     print(lmList[14])
    #     cv2.circle(img, (lmList[14][1], lmList[14][2]), 15, (0,0,255), cv2.FILLED)

    # Resize window
    cv2.namedWindow('Window', cv2.WINDOW_NORMAL)
    cv2.resizeWindow('Window', 800, 600)

    cTime = time.time()
    fps = 1/(cTime-pTime)
    pTime = cTime

    cv2.putText(img, str(int(fps)) + " FPS", (50, 70), cv2.FONT_HERSHEY_PLAIN, 5,
                (255, 0, 0), 3)
    
    cv2.imshow('Window', img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()