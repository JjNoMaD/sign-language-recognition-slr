import cv2

def extract_frames(video_path):
    cap = cv2.VideoCapture(video_path)
    frames = []

    fps = cap.get(cv2.CAP_PROP_FPS)
    interval = int(fps / 20) if fps > 0 else 1

    count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        if count % interval == 0:
            frame = cv2.resize(frame, (256, 256))
            frames.append(frame)
        
        count += 1

    cap.release()
    return frames