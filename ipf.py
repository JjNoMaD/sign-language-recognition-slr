import numpy as np

def frame_distance(f1, f2):
    return np.linalg.norm(f1.astype("float") - f2.astype("float"))

def get_pivotal_frames(frames, theta=1500):
    pivotal = []

    TF = frames[-1]  # last frame
    pivotal.append(TF)

    for i in range(len(frames)-2, -1, -1):
        dist = frame_distance(TF, frames[i])

        if dist > theta:
            pivotal.append(frames[i])
            TF = frames[i]

    pivotal = pivotal[::-1]  # reverse

    return pivotal[:7]   # VERY IMPORTANT (paper uses 7)