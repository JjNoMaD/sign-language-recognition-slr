import os
import numpy as np

from frame_extraction import extract_frames
from iif import get_indicator_frame
from ipf import get_pivotal_frames
from gss import get_skeleton_sequence

DATASET_DIR = "dataset"
PROCESSED_DIR = "processed"
TARGET_FRAMES = 7

def pad_or_trim_sequence(seq, target_len=7):
    if len(seq) == 0:
        return None

    seq = list(seq)

    if len(seq) > target_len:
        seq = seq[:target_len]

    while len(seq) < target_len:
        seq.append(seq[-1].copy())

    return np.array(seq, dtype=np.uint8)

def process_dataset():
    os.makedirs(PROCESSED_DIR, exist_ok=True)

    for word in sorted(os.listdir(DATASET_DIR)):
        word_path = os.path.join(DATASET_DIR, word)
        if not os.path.isdir(word_path):
            continue

        save_word_dir = os.path.join(PROCESSED_DIR, word)
        os.makedirs(save_word_dir, exist_ok=True)

        print(f"\n🔤 Processing word: {word}")

        for video_file in sorted(os.listdir(word_path)):
            if not video_file.lower().endswith(".mp4"):
                continue

            video_path = os.path.join(word_path, video_file)
            print(f"   🎥 {video_file}")

            frames = extract_frames(video_path)
            if len(frames) == 0:
                print("   ⚠️ No frames extracted, skipping")
                continue

            iif_frames = get_indicator_frame(frames)
            if len(iif_frames) == 0:
                print("   ⚠️ IIF returned no frames, skipping")
                continue

            pivots = get_pivotal_frames(iif_frames)
            if len(pivots) == 0:
                print("   ⚠️ IPF returned no frames, skipping")
                continue

            skeleton_seq = get_skeleton_sequence(pivots)
            skeleton_seq = pad_or_trim_sequence(skeleton_seq, TARGET_FRAMES)

            if skeleton_seq is None:
                print("   ⚠️ Skeleton sequence empty, skipping")
                continue

            save_name = os.path.splitext(video_file)[0] + ".npy"
            save_path = os.path.join(save_word_dir, save_name)
            np.save(save_path, skeleton_seq)

            print(f"   ✅ Saved {save_name} -> {skeleton_seq.shape}")

    print("\n🎉 Processing completed!")

if __name__ == "__main__":
    process_dataset()