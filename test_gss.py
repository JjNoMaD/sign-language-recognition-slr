from frame_extraction import extract_frames
from iif import get_indicator_frame
from ipf import get_pivotal_frames
from gss import extract_hand_keypoints

video_path = "dataset/abdomen/46176.mp4"

frames = extract_frames(video_path)
iif_frames = get_indicator_frame(frames)
ipf_frames = get_pivotal_frames(iif_frames)

valid_frames = []

for i, frame in enumerate(ipf_frames):
    keypoints = extract_hand_keypoints(frame)

    if len(keypoints) > 0:
        print(f"✅ Frame {i}: {len(keypoints)} keypoints")
        valid_frames.append(keypoints)
    else:
        print(f"❌ Frame {i}: No hand detected")

print("\nFinal usable frames:", len(valid_frames))