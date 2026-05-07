from frame_extraction import extract_frames
from iif import get_indicator_frame

video_path = "dataset/abdomen/46176.mp4"

frames = extract_frames(video_path)
print("Total frames:", len(frames))

iif_frames = get_indicator_frame(frames)
print("After IIF:", len(iif_frames))