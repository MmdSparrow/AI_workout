import os
import cv2
import time
import math
import numpy as np

from datetime import datetime
from pose_estimator import PoseEstimator

from common_configs import RESULTS_PATH, SAMPLE_BICEPS_CURL_VIDEO


cap = cv2.VideoCapture(SAMPLE_BICEPS_CURL_VIDEO)
video_pose_tracker = PoseEstimator()
# frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
# frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_width = 1080
frame_height = 720
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
now = datetime.now()
date_string = now.strftime("%Y-%m-%d_%H-%M-%S")
out = cv2.VideoWriter(
    os.path.join(RESULTS_PATH, f"pose_tracking_{date_string}.mp4"),
    fourcc,
    20.0,
    (frame_width, frame_height),
)

time_previous = 0
time_current = 0
ANGLE_MIN=25
ANGLE_MAX=180 
state= "" # touch_min, touch_max
counter=0
def angle_calculator(p1, p2, p3):
    return math.degrees(
        math.atan2(p3.y - p2.y, p3.x - p2.x) - math.atan2(p1.y - p2.y, p1.x - p2.x)
    )

def draw_counter(frame, count):
    cv2.putText(
        img=frame,
        text=f"{int(count)}",
        org=(500, 30),
        fontFace=cv2.FONT_HERSHEY_COMPLEX,
        fontScale=1,
        color=(255, 0, 255),
        thickness=2,
        lineType=cv2.LINE_AA,
    )
    

while cap.isOpened():
    ret, frame = cap.read()
    frame = cv2.resize(frame, (frame_width, frame_height))
    if not ret:
        break
    current_frame_timestamp = cap.get(cv2.CAP_PROP_POS_MSEC)
    time_current = time.time()
    fps = 1 / (time_current - time_previous)
    time_previous = time_current
    result = video_pose_tracker.track_frame(frame, current_frame_timestamp, True)
    result = result.pose_world_landmarks[0]
    angle= angle_calculator(result[11], result[13], result[15])
    angle_percentage = 100 - np.interp(angle, (ANGLE_MIN, ANGLE_MAX), (0, 100))
    if angle_percentage>90:
        if state=="touch_min":
            counter+=1
        state="touch_max"
    if angle_percentage<7:
        state="touch_min"
    draw_counter(frame, counter)
    out.write(frame)
    cv2.imshow("Pose Tracker", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()
