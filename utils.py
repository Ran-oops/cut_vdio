import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from moviepy.editor import VideoFileClip, ImageClip, TextClip, ColorClip, CompositeVideoClip, concatenate_videoclips
from PIL import Image, ImageDraw, ImageFont
import os
from moviepy.editor import *
from moviepy.config import change_settings


def filter_words() :
    nltk.download('stopwords')
    nltk.download('punkt')
    text = "this is a sample sentence, showing off the stop words filteration"
    word_tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    filtered_sentence=  [w for w in word_tokens if not w.lower() in stop_words]
    print(f"filtered sentence=={filtered_sentence}")



# 指定 ImageMagick 的路径
ImageMagick_path = r"C:\Program Files\ImageMagick-7.1.1-Q16-HDRI\magick.exe"
change_settings({"IMAGEMAGICK_BINARY": ImageMagick_path})

def concate_page():
    final_width, final_height = 1080, 1920
    video = VideoFileClip("lame.mp4")
    duration = video.duration
    target_video_height = int(final_height * 0.63)
    scaled_video = video.resize(height=target_video_height).set_duration(duration)
    scaled_video = scaled_video.set_position(('center', 180))
    background_color = ColorClip(size=(final_width, final_height), color=(241, 233, 130), duration=duration)

    top_text = "速记核心单词"
    top_text_clip = TextClip(top_text, fontsize=70, color="black", stroke_color="white", stroke_width=1, font='C:/Windows/Fonts/simhei.ttf', size=(final_width, 100))
    top_text_clip = top_text_clip.set_position(("center", 73.1)).set_duration(duration)

    bottom_text1 = "lame [leɪm]"
    bottom_text = """ 
    adj.瘸的，跛的，残疾的
                       
    妙记：我现在还很菜，很差劲，
    请拉(la)我(me)一把 
    """
    bottom_text1_clip = TextClip(bottom_text1, fontsize=50, color='black', stroke_color="white", stroke_width=1, font='C:/Windows/Fonts/micross.ttf', size=(final_width, 300))
    bottom_text1_clip = bottom_text1_clip.set_position(('center', 1270)).set_duration(duration)

    bottom_text_clip = TextClip(bottom_text, fontsize=50, color='black', stroke_color="white", stroke_width=1, font='C:/Windows/Fonts/simhei.ttf', size=(final_width, 320))
    bottom_text_clip = bottom_text_clip.set_position(('center', 1390)).set_duration(duration)

    final_video = CompositeVideoClip([background_color, scaled_video, top_text_clip, bottom_text_clip, bottom_text1_clip])
    final_video.write_videofile('demo_output.mp4', fps=24)

# concate_page()
def combine_text_video_together(v_type,video_path, top_text, bottom_text1, bottom_text, one_video_path):
    final_width, final_height = 1080, 1920
    video = VideoFileClip(video_path)
    duration = video.duration
    target_video_height = int(final_height * 0.63)
    scaled_video = video.resize(height=target_video_height).set_duration(duration)
    scaled_video = scaled_video.set_position(('center', 180))
    background_color = ColorClip(size=(final_width, final_height), color=(241, 233, 130), duration=duration)

    top_text = top_text
    top_text_clip = TextClip(top_text, fontsize=70, color="black", stroke_color="white", stroke_width=1,
                             font='C:/Windows/Fonts/simhei.ttf', size=(final_width, 100))
    top_text_clip = top_text_clip.set_position(("center", 73.1)).set_duration(duration)

    bottom_text1 = bottom_text1
    bottom_text = bottom_text
    if v_type == 0:
        bottom_text1_clip = TextClip(bottom_text1, fontsize=50, color='black', stroke_color="white", stroke_width=1,
                                     font='C:/Windows/Fonts/micross.ttf', size=(final_width, 320))
        bottom_text1_clip = bottom_text1_clip.set_position(('center', 1270)).set_duration(duration)

        bottom_text_clip = TextClip(bottom_text, fontsize=50, color='black', stroke_color="white", stroke_width=1,
                                    font='C:/Windows/Fonts/simhei.ttf', size=(final_width, 320))
        bottom_text_clip = bottom_text_clip.set_position(('center', 1415)).set_duration(duration)
    else:
        bottom_text1_clip = TextClip(bottom_text1, fontsize=80, color='black', stroke_color="white", stroke_width=1,
                                     font='C:/Windows/Fonts/micross.ttf', size=(final_width, 320))
        bottom_text1_clip = bottom_text1_clip.set_position(('center', 1300)).set_duration(duration)

        bottom_text_clip = TextClip(bottom_text, fontsize=80, color='black', stroke_color="white", stroke_width=1,
                                    font='C:/Windows/Fonts/simhei.ttf', size=(final_width, 320))
        bottom_text_clip = bottom_text_clip.set_position(('center', 1375)).set_duration(duration)

    final_video = CompositeVideoClip(
        [background_color, scaled_video, top_text_clip, bottom_text_clip, bottom_text1_clip])
    final_video.write_videofile(one_video_path, fps=24)


def concatenate_multiple_videos(video_list, final_video_path):
    # 读取所有视频文件
    to_concatenate_clips = [VideoFileClip(i) for i in video_list]

    # 确保所有视频的帧率一致
    fps = to_concatenate_clips[0].fps
    for clip in to_concatenate_clips:
        clip = clip.set_fps(fps)

    # 拼接视频片段
    final_clips = concatenate_videoclips(to_concatenate_clips, method='compose')

    # 输出最终视频，使用合理的编码设置
    final_clips.write_videofile(final_video_path, codec='libx264', fps=fps, preset='slow')




