# # -*- coding: utf-8 -*-
# import os
# from moviepy.video.io.VideoFileClip import VideoFileClip
# import pysrt
# from datetime import timedelta
#
# # 加载视频和字幕
# video_path = "C:/CODE/cutvideo/S09E16.mkv"
# srt_path = "C:/CODE/cutvideo/S09E16.srt"
# keyword = "Can"  # 你要找的关键词
# output_path = f"C:/CODE/cutvideo/clip_with_{keyword}.mp4"
#
# # 加载视频和字幕文件
# video = VideoFileClip(video_path)
# subtitles = pysrt.open(srt_path, encoding='gbk')
#
#
# for subtitle in subtitles:
#     print(f"subtitle=={subtitle}")
#     if keyword in subtitle.text:
#         start_time = timedelta(hours=subtitle.start.hours, minutes=subtitle.start.minutes,
#                                seconds=subtitle.start.seconds, milliseconds=subtitle.start.milliseconds).total_seconds()
#         end_time = timedelta(hours=subtitle.end.hours, minutes=subtitle.end.minutes, seconds=subtitle.end.seconds,
#                              milliseconds=subtitle.end.milliseconds).total_seconds()
#         print(f"Found the word '{keyword}' in subtitle: {subtitle.text}")
#         print(f"Clip from {start_time} to {end_time}")
#
#         # 剪辑包含关键词的片段
#         clip = video.subclip(start_time, end_time)
#         clip.write_videofile(output_path)
#
#         # 使用ffmpeg将字幕嵌入视频
#         # os.system(
#         #     f'ffmpeg -i {output_path} -vf subtitles={srt_path}:force_style="Fontsize=24" {output_path}_with_subs.mp4')
#         os.system(
#             f'ffmpeg -i "{output_path}" -vf "subtitles={srt_path}:force_style=\\\'Fontsize=24\\\'" "{output_path}_with_subs.mp4"')
#
#         break
#


# -*- coding: utf-8 -*-
# import os
# from moviepy.video.io.VideoFileClip import VideoFileClip
# import pysrt
# from datetime import timedelta
#
# # 加载视频和字幕
# video_path = r"C:/CODE/cutvideo/S09E16.mkv"
# srt_path = r"C:/CODE/cutvideo/S09E16.srt"
# keyword = "Can"  # 你要找的关键词
# output_path = fr"C:/CODE/cutvideo/clip_with_{keyword}.mp4"
#
# # 加载视频和字幕文件
# video = VideoFileClip(video_path)
# subtitles = pysrt.open(srt_path, encoding='gbk')
#
# # 查找包含关键词的字幕
# for subtitle in subtitles:
#     print(f"subtitle=={subtitle}")
#     if keyword in subtitle.text:
#         start_time = timedelta(hours=subtitle.start.hours, minutes=subtitle.start.minutes,
#                                seconds=subtitle.start.seconds, milliseconds=subtitle.start.milliseconds).total_seconds()
#         end_time = timedelta(hours=subtitle.end.hours, minutes=subtitle.end.minutes,
#                              seconds=subtitle.end.seconds, milliseconds=subtitle.end.milliseconds).total_seconds()
#         print(f"Found the word '{keyword}' in subtitle: {subtitle.text}")
#         print(f"Clip from {start_time} to {end_time}")
#
#         # 剪辑包含关键词的片段
#         clip = video.subclip(start_time, end_time)
#         # clip.write_videofile(output_path)
#
#         # 使用ffmpeg将字幕嵌入视频
#         print(f"output_path=={output_path}")
#         print(fr'ffmpeg -i "{output_path}" -vf subtitles="{srt_path}" "{output_path}_with_subs.mp4"')
#         os.system(f'ffmpeg -i "{output_path}" -vf subtitles="{srt_path}" "{output_path}_with_subs.mp4"')
#
#         break


# -*- coding: utf-8 -*-
import os
from moviepy.video.io.VideoFileClip import VideoFileClip
import pysrt
from datetime import timedelta

# 加载视频和字幕
# video_path = "raw/S09E16.mkv"
video_path = "raw/S07E04.mkv"
srt_path = "raw/S07E04.srt"
# srt_path = "raw/S09E16.srt"
# keyword = "Can"  # 你要找的关键词
keyword = "lame"  # 你要找的关键词
output_path = f"./"

# 加载视频和字幕文件
video = VideoFileClip(video_path)
# subtitles = pysrt.open(srt_path, encoding='utf-8')
subtitles = pysrt.open(srt_path, encoding='gbk')

def format_time(time):
    return str(time)[:-3].replace('.', ',')  # Remove milliseconds and replace '.' with ','


# 查找包含关键词的字幕
for subtitle in subtitles:
    if keyword in subtitle.text:
        start_time = timedelta(hours=subtitle.start.hours, minutes=subtitle.start.minutes, seconds=subtitle.start.seconds, milliseconds=subtitle.start.milliseconds).total_seconds()
        end_time = timedelta(hours=subtitle.end.hours, minutes=subtitle.end.minutes, seconds=subtitle.end.seconds, milliseconds=subtitle.end.milliseconds).total_seconds()
        print(f"Found the word '{keyword}' in subtitle: {subtitle.text}")
        print(f"Clip from {start_time} to {end_time}")

        # 剪辑包含关键词的片段
        clip = video.subclip(start_time, end_time)
        without_movie_path = os.path.join(output_path, f"clip_with_{keyword}.mp4")
        clip.write_videofile(without_movie_path)

        # 生成包含关键词片段的SRT文件
        clip_srt_path = os.path.join(output_path, f"clip_with_{keyword}.srt")
        clip_start_time = timedelta(hours=subtitle.start.hours, minutes=subtitle.start.minutes,
                                    seconds=subtitle.start.seconds, milliseconds=subtitle.start.milliseconds)

        # Adjusted subtitles for the new clip
        with open(clip_srt_path, 'w', encoding='utf-8') as f:
            start = "00:00:00,000"
            end = format_time(timedelta(seconds=end_time - start_time))
            f.write(f"1\n{start} --> {end}\n{subtitle.text}\n")

        # 使用ffmpeg将字幕嵌入视频

        final_path = os.path.join(output_path, f"final_{keyword}_with_subs.mp4")
        os.system(f"cd {output_path}")
        os.system(f'ffmpeg -i "clip_with_{keyword}.mp4" -vf subtitles="clip_with_{keyword}.srt" final_{keyword}_with_subs.mp4')
        # os.system(f'ffmpeg -i "{without_movie_path}" -vf subtitles="{clip_srt_path}" {final_path}')
        os.remove(f"clip_with_{keyword}.mp4")
        os.remove(f"clip_with_{keyword}.srt")
        break





