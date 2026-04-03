def generate_gesture_frames():
    import cv2
    import mediapipe as mp
    import math

    mp_hands = mp.solutions.hands
    mp_pose = mp.solutions.pose
    mp_draw = mp.solutions.drawing_utils

    def calculate_distance(p1, p2):
        return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)

    def detect_hand_gesture(hand_landmarks):
        thumb_tip = hand_landmarks.landmark[4]
        index_tip = hand_landmarks.landmark[8]
        middle_tip = hand_landmarks.landmark[12]
        ring_tip = hand_landmarks.landmark[16]
        pinky_tip = hand_landmarks.landmark[20]

        index_pip = hand_landmarks.landmark[6]
        middle_pip = hand_landmarks.landmark[10]
        ring_pip = hand_landmarks.landmark[14]
        pinky_pip = hand_landmarks.landmark[18]

        fingers_up = 0

        if index_tip.y < index_pip.y:
            fingers_up += 1
        if middle_tip.y < middle_pip.y:
            fingers_up += 1
        if ring_tip.y < ring_pip.y:
            fingers_up += 1
        if pinky_tip.y < pinky_pip.y:
            fingers_up += 1

        pinch_distance = calculate_distance(thumb_tip, index_tip)

        if pinch_distance < 0.05:
            return "Pinch"
        elif fingers_up == 4:
            return "Open Palm"
        elif fingers_up == 0:
            return "Fist"
        elif fingers_up == 1:
            return "One Finger"
        elif fingers_up == 2:
            return "Two Fingers"
        else:
            return "Unknown"

    def detect_body_pose(pose_landmarks):
        left_wrist = pose_landmarks.landmark[15]
        right_wrist = pose_landmarks.landmark[16]
        left_shoulder = pose_landmarks.landmark[11]
        right_shoulder = pose_landmarks.landmark[12]

        if left_wrist.y < left_shoulder.y and right_wrist.y < right_shoulder.y:
            return "Both Hands Up"
        elif left_wrist.y < left_shoulder.y:
            return "Left Hand Up"
        elif right_wrist.y < right_shoulder.y:
            return "Right Hand Up"
        else:
            return "Neutral Pose"

    cap = cv2.VideoCapture(0)

    hands = mp_hands.Hands(
        static_image_mode=False,
        max_num_hands=2,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )

    pose = mp_pose.Pose(
        static_image_mode=False,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        hand_results = hands.process(rgb)
        pose_results = pose.process(rgb)

        hand_text = "No Hand"
        pose_text = "No Pose"

        if hand_results.multi_hand_landmarks:
            for hand_landmarks in hand_results.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                hand_text = detect_hand_gesture(hand_landmarks)

        if pose_results.pose_landmarks:
            mp_draw.draw_landmarks(frame, pose_results.pose_landmarks, mp_pose.POSE_CONNECTIONS)
            pose_text = detect_body_pose(pose_results.pose_landmarks)

        cv2.putText(frame, f"Hand: {hand_text}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.putText(frame, f"Pose: {pose_text}", (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        ret, buffer = cv2.imencode(".jpg", frame)
        frame_bytes = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + frame_bytes + b"\r\n"
        )

    cap.release()