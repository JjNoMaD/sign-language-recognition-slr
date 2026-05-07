import os
import json
import shutil
from words import SELECTED_WORDS

VIDEO_DIR = "raw_videos"
OUTPUT_DIR = "dataset"
JSON_PATH = os.path.join("WLASL", "start_kit", "WLASL_v0.3.json")

def prepare_dataset():
    print("🚀 Preparing dataset using correct labels...")

    # Check if video directory exists
    if not os.path.exists(VIDEO_DIR):
        print("❌ VIDEO_DIR not found:", VIDEO_DIR)
        return

    print("📁 Total videos available:", len(os.listdir(VIDEO_DIR)))

    # Load JSON
    with open(JSON_PATH, "r") as f:
        data = json.load(f)

    for entry in data:
        word = entry["gloss"]

        if word not in SELECTED_WORDS:
            continue

        print(f"\n🔤 Processing word: {word}")

        word_path = os.path.join(OUTPUT_DIR, word)
        os.makedirs(word_path, exist_ok=True)

        count = 0

        for instance in entry["instances"]:
            if count >= 30:   # number of videos per word
                break

            video_id = instance["video_id"]

            # Match with downloaded files
            for file in os.listdir(VIDEO_DIR):
                try:
                    file_id = int(file.split(".")[0])
                    vid_id = int(video_id)
                except:
                    continue

                if file_id == vid_id:
                    src = os.path.join(VIDEO_DIR, file)
                    dest = os.path.join(word_path, file)

                    shutil.copy(src, dest)
                    count += 1
                    print(f"   ✅ Copied {file}")
                    break

        print(f"   📊 Total videos for {word}: {count}")

    print("\n🎉 Dataset created correctly!")

if __name__ == "__main__":
    prepare_dataset()