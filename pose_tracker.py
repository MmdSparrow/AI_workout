import cv2 as cv2
import mediapipe as mp

from config import RESOURCE_PATH
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision import drawing_utils
from mediapipe.tasks.python.vision import drawing_styles


class PoseTracker:
    def __init__(
        self,
        min_pose_detection_confidence=0.5,
        min_pose_presence_confidence=0.5,
        min_tracking_confidence=0.5,
        num_poses=1,
        output_segmentation_masks=False,
        model_asset_path=RESOURCE_PATH,
    ):
        base_options = python.BaseOptions(
            model_asset_path=model_asset_path,  # load model from file
            model_asset_buffer=None,  # load model from memory
            delegate=None,  # CPU, GPU, specialized accelerators (depending on the platform)
        )
        VisionRunningMode = mp.tasks.vision.RunningMode
        options = vision.PoseLandmarkerOptions(
            base_options=base_options,
            min_pose_detection_confidence=min_pose_detection_confidence,
            min_pose_presence_confidence=min_pose_presence_confidence,
            min_tracking_confidence=min_tracking_confidence,
            num_poses=num_poses,
            output_segmentation_masks=output_segmentation_masks,
            running_mode=VisionRunningMode.VIDEO,  # IMAGE, LIVE_STREAM, VIDEO
        )
        self.landmarker_detector = vision.PoseLandmarker.create_from_options(options)

    def track_frame(
        self, frame, current_frame_timestamp, draw_landamrks=False, fps=None
    ):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

        result = self.landmarker_detector.detect_for_video(
            mp_image, int(current_frame_timestamp)
        )
        if fps is not None:
            self.__draw_fps(frame, fps)
        if result.pose_landmarks:
            if draw_landamrks:
                self.__draw_landmarks_on_image(frame, result.pose_landmarks)
            return result.pose_landmarks

    def __draw_fps(self, frame, fps):
        cv2.putText(
            img=frame,
            text=f"FPS: {int(fps)}",
            org=(5, 30),
            fontFace=cv2.FONT_HERSHEY_COMPLEX,
            fontScale=1,
            color=(255, 0, 255),
            thickness=2,
            lineType=cv2.LINE_AA,
        )

    def __draw_landmarks_on_image(self, rgb_image, result_pose_landmarks):
        pose_landmark_style = drawing_styles.get_default_pose_landmarks_style()
        pose_connection_style = drawing_utils.DrawingSpec(
            color=(0, 255, 0),
            thickness=2,
            circle_radius=2,
        )
        for pose_landmark in result_pose_landmarks:
            drawing_utils.draw_landmarks(
                image=rgb_image,
                landmark_list=pose_landmark,
                connections=vision.PoseLandmarksConnections.POSE_LANDMARKS,
                landmark_drawing_spec=pose_landmark_style,
                connection_drawing_spec=pose_connection_style,
                is_drawing_landmarks=True,
            )

    def __draw_landmarks_on_image_custom(self, rgb_image, result_pose_landmark):
        pass