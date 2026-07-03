
import numpy as np

from enum import Enum
from workouts.workout import Workout

from workouts.biceps_curl_configs import (
    ANGLE_MIN,
    ANGLE_MAX,
    ANGLE_PERCENTAGE_MAX_THERESHOLD,
    ANGLE_PERCENTAGE_MIN_THERESHOLD,
)
from workouts.common_configs import NEEDED_FRAMES_OVER_OR_UNDER_THERSHOLD_TO_COUNT_REP


class BicepsCurl(Workout):

    class __STATE(Enum):
        TOUCH_MAX = 1
        TOUCH_MIN = 2
        
    def __init__(self):
        super().__init__()
        self.__state = None
        self._needed_frames_over_thershold_to_count_move= 0
        self._needed_frames_under_thershold_to_count_move= 0
        


    def reps_counter(self, pose_landmark):
        angle = self.angle_calculator(pose_landmark[11], pose_landmark[13], pose_landmark[15])
        print(angle)
        angle_percentage = 100 - np.interp(angle, (ANGLE_MIN, ANGLE_MAX), (0, 100))
        if angle_percentage > ANGLE_PERCENTAGE_MAX_THERESHOLD:
            if self.__state == self.__STATE.TOUCH_MIN:
                self._needed_frames_under_thershold_to_count_move=0
                if self._needed_frames_over_thershold_to_count_move< NEEDED_FRAMES_OVER_OR_UNDER_THERSHOLD_TO_COUNT_REP:
                    self._needed_frames_over_thershold_to_count_move+=1
                else:
                    self._needed_frames_over_thershold_to_count_move=0
                    self._count += 1
                    self.__state = self.__STATE.TOUCH_MAX
        if angle_percentage < ANGLE_PERCENTAGE_MIN_THERESHOLD:
            self._needed_frames_over_thershold_to_count_move= 0
            if self._needed_frames_under_thershold_to_count_move< NEEDED_FRAMES_OVER_OR_UNDER_THERSHOLD_TO_COUNT_REP:
                self._needed_frames_under_thershold_to_count_move+=1
            else:
                self._needed_frames_under_thershold_to_count_move=0
                self.__state = self.__STATE.TOUCH_MIN

    def rules(self, pose_world_landmark):
        # elbow must be statble (1- ditance from shoulder must be stable 2- Average over several frame)
        pass