
import cv2
import time
from pose_tracker import PoseTracker

cap = cv2.VideoCapture(1)
video_pose_tracker= PoseTracker()
time_previous = 0
time_current = 0
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    current_frame_timestamp= cap.get(cv2.CAP_PROP_POS_MSEC)
    time_current = time.time()
    fps = 1 / (time_current - time_previous)
    time_previous = time_current
    result= video_pose_tracker.track_frame(frame, current_frame_timestamp, True, fps)
    cv2.imshow("Pose Tracker", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

del video_pose_tracker