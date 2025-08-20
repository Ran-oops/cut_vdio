import json
import os
import random
from moviepy.editor import VideoFileClip, concatenate_videoclips, vfx
from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector
from auto_cut_main import combine_text_video_together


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
    crossfade_duration = 0.01  # 1 second crossfade duration
    clips = [clip.crossfadein(crossfade_duration) for clip in clips]
    new_video = concatenate_videoclips(clips, method="compose", padding=-crossfade_duration)
    # new_video = concatenate_videoclips(clips, method="compose")
    try:
        video_folder = os.path.basename(video_path).replace(".mp4", "")
        tmp_folder = f"output/{video_folder}"
        if not os.path.exists(tmp_folder):
            os.makedirs(tmp_folder)
            print(f"文件夹 '{tmp_folder}' 已创建。")
        else:
            print(f"文件夹 '{tmp_folder}' 已存在。")
        tmp_path = f"output/{video_folder}/{os.path.basename(video_path)}"
        new_video.write_videofile(tmp_path, codec='libx264')

        # Crop the video to keep only the middle half of its height
        cropped_video = crop_video_vertically(tmp_path, tmp_folder)

        try:
            with open("config.json", "r", encoding="utf-8") as file:
                config = json.load(file)
        except:
            with open("config.json", "r", encoding="gbk") as file:
                config = json.load(file)

        keyword_text = config['detail']
        top_text = "英语地道表达"
        vtype = 1
        ori_keyword = " ".join(os.path.basename(video_path).replace(".mp4", "").split("_"))
        combine_text_video_together(vtype, cropped_video, top_text, keyword_text[ori_keyword]["phonetic"],
                                    "\n".join(keyword_text[ori_keyword]["bottom"]),
                                    f"output/{video_folder}/final_{os.path.basename(video_path)}")
        print("finish combine text and video together")
    finally:
        video.close()  # Ensure resources are cleaned up
        for clip in clips:
            clip.close()


def crop_video_vertically(video_path, output_folder):
    video = VideoFileClip(video_path)
    height = video.size[1]
    top = height // 3.5 # 1/4 from the top
    bottom = height - top  # 1/4 from the bottom
    cropped = video.crop(y1=top, y2=bottom)

    cropped_path = os.path.join(output_folder, "cropped_" + os.path.basename(video_path))
    cropped.write_videofile(cropped_path, codec='libx264')
    video.close()
    cropped.close()
    return cropped_path


def process_all_videos(video_folder):
    for video_filename in os.listdir(video_folder):
        if video_filename.endswith('.mp4'):
            video_path = os.path.join(video_folder, video_filename)
            split_and_reorder_video(video_path)


# video_folder = 'path/to/your/videos'
# process_all_videos(video_folder)
video_folder = 'raw/sentence_folder'
process_all_videos(video_folder)
