import cv2
import mediapipe as mp
import numpy as np
import random
import math
import colorsys

# ---------------- INITIAL SETTINGS ----------------

camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not camera.isOpened():
    print("Error: Cannot access webcam.")
    exit()

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.6
)

particles = []
trails = {}

frame_count = 0

# ---------------- COLORS ----------------

def neon_color():
    hue = (frame_count * 0.008) % 1.0
    rgb = colorsys.hsv_to_rgb(hue, 1, 1)
    return tuple(int(c * 255) for c in rgb[::-1])


# ---------------- PARTICLES ----------------

def create_explosion(x, y):
    for i in range(45):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2, 9)

        particles.append({
            "x": x,
            "y": y,
            "vx": math.cos(angle) * speed,
            "vy": math.sin(angle) * speed,
            "life": random.randint(20, 45),
            "size": random.randint(2, 5)
        })


def update_particles(frame):
    for p in particles[:]:
        p["x"] += p["vx"]
        p["y"] += p["vy"]

        # Gravity effect
        p["vy"] += 0.08

        p["life"] -= 1

        if p["life"] <= 0:
            particles.remove(p)
            continue

        color = neon_color()

        cv2.circle(
            frame,
            (int(p["x"]), int(p["y"])),
            p["size"],
            color,
            -1
        )


# ---------------- HAND DETECTION ----------------

def finger_position(hand, index, width, height):
    point = hand.landmark[index]
    return (
        int(point.x * width),
        int(point.y * height)
    )


def fingers_up(hand):
    tips = [8, 12, 16, 20]
    joints = [6, 10, 14, 18]

    count = 0

    for tip, joint in zip(tips, joints):
        if hand.landmark[tip].y < hand.landmark[joint].y:
            count += 1

    return count


# ---------------- MAIN LOOP ----------------

while camera.isOpened():
    success, frame = camera.read()

    if not success:
        print("Error: Cannot read webcam frame.")
        break

    frame_count += 1

    # Mirror webcam
    frame = cv2.flip(frame, 1)

    height, width, _ = frame.shape

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    results = hands.process(rgb_frame)

    # Overlay for effects
    overlay = frame.copy()

    detected_hands = 0

    if results.multi_hand_landmarks:
        detected_hands = len(results.multi_hand_landmarks)

        for hand_index, hand in enumerate(
            results.multi_hand_landmarks
        ):
            color = neon_color()

            # ---------------- HAND SKELETON ----------------

            mp_draw.draw_landmarks(
                overlay,
                hand,
                mp_hands.HAND_CONNECTIONS,

                mp_draw.DrawingSpec(
                    color=color,
                    thickness=3,
                    circle_radius=4
                ),

                mp_draw.DrawingSpec(
                    color=(255, 255, 255),
                    thickness=2
                )
            )

            # ---------------- FINGER TIPS ----------------

            tips = [4, 8, 12, 16, 20]

            for tip in tips:
                x, y = finger_position(
                    hand, tip, width, height
                )

                # Outer glow
                cv2.circle(
                    overlay,
                    (x, y),
                    22,
                    color,
                    2
                )

                # Inner glowing point
                cv2.circle(
                    overlay,
                    (x, y),
                    7,
                    (255, 255, 255),
                    -1
                )

                # ---------------- FINGER TRAILS ----------------

                key = (hand_index, tip)

                if key not in trails:
                    trails[key] = []

                trails[key].append((x, y))

                # Keep last 18 positions
                trails[key] = trails[key][-18:]

                for i in range(1, len(trails[key])):
                    cv2.line(
                        overlay,
                        trails[key][i - 1],
                        trails[key][i],
                        color,
                        max(1, i // 3)
                    )

            # ---------------- PALM POSITION ----------------

            palm_x, palm_y = finger_position(
                hand, 9, width, height
            )

            # ---------------- GESTURE DETECTION ----------------

            count = fingers_up(hand)

            if count == 4:
                gesture = "OPEN PALM"

                # Particle explosion
                if frame_count % 12 == 0:
                    create_explosion(
                        palm_x,
                        palm_y
                    )

            elif count == 0:
                gesture = "FIST"

            elif count == 1:
                gesture = "POINTING"

            elif count == 2:
                gesture = "PEACE SIGN"

            else:
                gesture = "GESTURE DETECTED"

            # ---------------- GESTURE TEXT ----------------

            cv2.putText(
                overlay,
                gesture,
                (max(10, palm_x - 80), max(30, palm_y - 50)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

    # ---------------- PARTICLE EFFECTS ----------------

    update_particles(overlay)

    # ---------------- GLOW EFFECT ----------------

    glow = cv2.GaussianBlur(
        overlay,
        (21, 21),
        0
    )

    final_frame = cv2.addWeighted(
        overlay,
        1,
        glow,
        0.5,
        0
    )

    # ---------------- HUD ----------------

    cv2.rectangle(
        final_frame,
        (15, 15),
        (300, 110),
        (20, 20, 20),
        -1
    )

    cv2.putText(
        final_frame,
        "NEON HAND STUDIO",
        (30, 48),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        neon_color(),
        2
    )

    cv2.putText(
        final_frame,
        f"HANDS: {detected_hands}",
        (30, 85),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    cv2.putText(
        final_frame,
        "Press Q to EXIT",
        (width - 230, height - 25),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (255, 255, 255),
        2
    )

    # ---------------- DISPLAY ----------------

    cv2.imshow(
        "AI NEON HAND EFFECTS",
        final_frame
    )

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


# ---------------- CLEANUP ----------------

camera.release()
hands.close()
cv2.destroyAllWindows()