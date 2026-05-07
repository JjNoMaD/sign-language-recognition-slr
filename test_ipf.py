from frame_extraction import extract_frames
from iif import get_indicator_frame
from ipf import get_pivotal_frames

video_path = "dataset/abdomen/46176.mp4"

# Step 1: Extract frames
frames = extract_frames(video_path)
print("Total frames:", len(frames))

# Step 2: Apply IIF
iif_frames = get_indicator_frame(frames)
print("After IIF:", len(iif_frames))

# Step 3: Apply IPF
pivots = get_pivotal_frames(iif_frames)
print("Pivotal frames:", len(pivots))