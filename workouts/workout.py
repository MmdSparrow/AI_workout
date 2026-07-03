import cv2
import math

from pose_estimator import PoseEstimator


class Workout:
    def __init__(self):
        self.__pose_estimator = PoseEstimator()
        self._count = 0

    def angle_calculator(self, p1, p2, p3):
        return math.degrees(math.atan2(p3.y - p2.y, p3.x - p2.x) - math.atan2(p1.y - p2.y, p1.x - p2.x))

    def track_frame(self, frame, current_frame_timestamp, draw_landmakrs=False, fps=None):
        return self.__pose_estimator.track_frame(frame, current_frame_timestamp, draw_landmakrs, fps)

    def draw_count_on_frame(self, frame):
        cv2.putText(
            img=frame,
            text=f"Reps: {int(self._count)}",
            org=(5, 30),
            fontFace=cv2.FONT_HERSHEY_COMPLEX,
            fontScale=1,
            color=(255, 0, 255),
            thickness=2,
            lineType=cv2.LINE_AA,
        )
