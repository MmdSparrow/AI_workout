<h1 align="center">AI Workout Trainer</h1>

<p align="center">
    <img src="https://img.shields.io/badge/Python-3.x-blue.svg">
    <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-green.svg">
    <img src="https://img.shields.io/badge/MediaPipe-Pose%20Estimation-orange.svg">
    <img src="https://img.shields.io/badge/License-MIT-red.svg">
</p>

An AI-powered **workout assistant** built with **Python**, **OpenCV**, and **MediaPipe Pose**. The project analyzes human body posture in real time, recognizes workout movements, and provides exercise-related feedback.

> **Current Status:** The project is under active development. At the moment, it supports **Biceps Curl** exercise with automatic repetition counting. More exercises and posture analysis features will be added in future releases.

## Overview

The system follows the following workflow:

1. **Video Capture** – Capture frames from a webcam or video file.
2. **Pose Estimation** – Detect full-body landmarks using MediaPipe Pose.
3. **Exercise Analysis** – Analyze body joint positions to recognize workout movements.
4. **Repetition Counting** – Count completed repetitions based on body motion.
5. **Visualization** – Display pose landmarks, exercise information, and repetition count on the video.

## Current Features

### 🔹 Pose Estimation

- Real-time full-body pose detection
- 33 body landmark tracking
- Robust landmark estimation using MediaPipe Pose

### 🔹 Biceps Curl Detection

- Detects biceps curl movement
- Counts completed repetitions
- Displays repetition count on the output video

## Technologies Used

### 🔹 OpenCV

- Video capture
- Image processing
- Visualization
- Video recording

### 🔹 MediaPipe Pose

- Real-time human pose estimation
- 33 body landmark detection
- Pose tracking across video frames

### 🔹 Python

- Exercise logic
- Motion analysis
- Repetition counting

## Results

<p align="center">
    <img src="./assets/demo.gif" alt="AI Workout Demo" width="800">
</p>

## Planned Features

The following features are planned for future releases:

- 💪 Support for multiple exercises
  - Squat
  - Push-up
  - Shoulder Press
  - Lateral Raise
  - Plank
  - Lunges
  - Deadlift
  - More...

- 📊 Real-time posture analysis

- ⚠️ Exercise error detection

- 💬 Live coaching and corrective feedback

- 🎯 Display user objectives (e.g., "Keep your elbows still", "Lower your shoulders", "Extend your arm completely") in the console and on the video output

- 📈 Workout statistics and performance summary

- 👥 Multi-person support

## Future Vision

The long-term goal of this project is to develop a lightweight AI personal trainer capable of analyzing multiple exercises in real time, counting repetitions, detecting incorrect form, and providing personalized feedback to help users perform workouts safely and effectively.