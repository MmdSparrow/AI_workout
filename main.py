import os
import cv2
import time

from datetime import datetime
from workouts.biceps_curl import BicepsCurl

from common_configs import RESULTS_PATH, SAMPLE_BICEPS_CURL_VIDEO


cap = cv2.VideoCapture(SAMPLE_BICEPS_CURL_VIDEO)
biceps_curl = BicepsCurl()
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) - 400
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
now = datetime.now()
date_string = now.strftime("%Y-%m-%d_%H-%M-%S")
out = cv2.VideoWriter(
    os.path.join(RESULTS_PATH, f"AI_workout_{date_string}.mp4"),
    fourcc,
    20.0,
    (frame_width, frame_height),
)

time_previous = 0
time_current = 0
while cap.isOpened():
    ret, frame = cap.read()
    frame = cv2.resize(frame, (frame_width, frame_height))
    if not ret:
        break
    current_frame_timestamp = cap.get(cv2.CAP_PROP_POS_MSEC)
    time_current = time.time()
    fps = 1 / (time_current - time_previous)
    time_previous = time_current
    result = biceps_curl.track_frame(frame, current_frame_timestamp, True, fps)
    biceps_curl.reps_counter(result.pose_landmarks[0])
    biceps_curl.draw_count_on_frame(frame)
    out.write(frame)
    cv2.imshow("AI Workout", frame)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
out.release()
cv2.destroyAllWindows()
