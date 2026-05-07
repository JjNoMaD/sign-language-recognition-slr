import os
from frame_extraction import extract_frames

DATASET_PATH = "dataset/"

print("🚀 Starting test...")

words = os.listdir(DATASET_PATH)
print("Words found:", words)

for word in words:
    word_path = os.path.join(DATASET_PATH, word)
    
    videos = os.listdir(word_path)
    print(f"{word} → videos:", videos)

    if len(videos) == 0:
        print("⚠️ No videos inside", word)
        continue

    video_path = os.path.join(word_path, videos[0])
    print("Processing:", video_path)

    frames = extract_frames(video_path)
    
    print(f"✅ {word} → {len(frames)} frames extracted")
    break