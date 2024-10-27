import os
import random
from moviepy.editor import VideoFileClip, concatenate_videoclips, vfx
from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector


def detect_scenes(video_path):
    video = open_video(video_path)
    scene_manager = SceneManager()
    scene_manager.add_detector(ContentDetector(threshold=20.0))
    scene_manager.detect_scenes(video, show_progress=True)
    return scene_manager.get_scene_list()


def split_and_reorder_video(video_path):
    scenes = detect_scenes(video_path)
    video = VideoFileClip(video_path)
    clips = [video.subclip(start_time.get_seconds(), end_time.get_seconds()) for start_time, end_time in scenes]

    if len(clips) <= 1:
        print("Only detected one or no scenes. Adjust threshold.")
        return

    random.shuffle(clips)

    # Apply crossfade effect to each clip
    crossfade_duration = 0.1  # 1 second crossfade duration
    clips = [clip.crossfadein(crossfade_duration) for clip in clips]

    new_video = concatenate_videoclips(clips, method="compose", padding=-crossfade_duration)

    try:
        new_video.write_videofile(f"processed_{os.path.basename(video_path)}", codec='libx264')
    finally:
        video.close()  # Ensure resources are cleaned up
        for clip in clips:
            clip.close()


def process_all_videos(video_folder):
    for video_filename in os.listdir(video_folder):
        if video_filename.endswith('.mp4'):
            video_path = os.path.join(video_folder, video_filename)
            split_and_reorder_video(video_path)


# video_folder = 'path/to/your/videos'
# process_all_videos(video_folder)

video_folder = 'raw/sentence_folder'
process_all_videos(video_folder)
