def get_indicator_frame(frames, target_frames=50):
    if len(frames) == 0:
        return []

    total = len(frames)
    step = max(total // target_frames, 1)

    selected = []
    for i in range(0, total, step):
        selected.append(frames[i])

    return selected[:target_frames]