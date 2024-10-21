import os
from moviepy.video.io.VideoFileClip import VideoFileClip
import pysrt
from datetime import timedelta, datetime
from utils import *
import glob

def format_time(time):
    return str(time)[:-3].replace('.', ',')  # Remove milliseconds and replace '.' with ','

def read_original_video_keyword(worddict):
    for key in worddict.keys():
        video_path = f"raw/{key}.mkv"
        srt_path = f"raw/{key}.srt"
        keyword = worddict[key]  # 要找的关键词
        # output_path = f"./"
        output_path = f"./{keyword}"
        if not os.path.exists(output_path):
            # 如果不存在，则创建文件夹
            os.makedirs(output_path)
            print(f"文件夹 '{output_path}' 已创建。")
        else:
            print(f"文件夹 '{output_path}' 已存在。")

        # 加载视频和字幕文件
        video = VideoFileClip(video_path)
        try:
            subtitles = pysrt.open(srt_path, encoding='gbk')
        except:
            subtitles = pysrt.open(srt_path, encoding='utf-8')

        # 查找包含关键词的字幕
        for subtitle in subtitles:
            if keyword in subtitle.text:
                start_time = timedelta(hours=subtitle.start.hours, minutes=subtitle.start.minutes,
                                       seconds=subtitle.start.seconds, milliseconds=subtitle.start.milliseconds).total_seconds()
                end_time = timedelta(hours=subtitle.end.hours, minutes=subtitle.end.minutes,
                                     seconds=subtitle.end.seconds, milliseconds=subtitle.end.milliseconds).total_seconds()
                print(f"Found the word '{keyword}' in subtitle: {subtitle.text}")
                print(f"Clip from {start_time} to {end_time}")

                # 剪辑包含关键词的片段
                timestamp1 = datetime.now().strftime("%H%M%S")
                clip = video.subclip(start_time, end_time)
                without_movie_path = os.path.join(output_path, f"{keyword}_{timestamp1}.mp4")
                clip.write_videofile(without_movie_path)

                # 生成包含关键词片段的SRT文件
                clip_srt_path = os.path.join(output_path, f"{keyword}_{timestamp1}.srt")

                # Adjusted subtitles for the new clip
                with open(clip_srt_path, 'w', encoding='utf-8') as f:
                    start = "00:00:00,000"
                    end = format_time(timedelta(seconds=end_time - start_time))
                    f.write(f"1\n{start} --> {end}\n{subtitle.text}\n")

                # 使用ffmpeg将字幕嵌入视频
                # timesytamp = datetime.now().strftime("%H%M%S")
                # final_output_path = os.path.join(output_path, f"{keyword}_{timesytamp}.mp4")
                # os.system(f'ffmpeg -i "{without_movie_path}" -vf subtitles="{clip_srt_path}" "{final_output_path}"')

                # Clean up temporary files
                # os.remove(without_movie_path)
                # os.remove(clip_srt_path)
                # break
        video.close()  # 关闭视频文件释放资源

if __name__ == '__main__':
    # worddict = {'S03E23': 'conquer', 'S09E16': 'economy', 'S07E04': 'lame', 'S08E09': 'lame'}
    # worddict = {'S03E23': 'conquer', 'S09E16': 'economy', 'S08E06': 'temper'}
    # worddict = {'S09E16': 'Are you okay with that'}
    # worddict = {'S08E06': 'temper'}
    worddict = {'S07E04': 'lame'}
    # worddict = {'S03E01': 'intimate'}
    keyword_text = {'lame': ["lame [leɪm]",
    """ 
    adj.瘸的，跛的，残疾的
                       
    妙记：我现在还很菜，很差劲，
    请拉(la)我(me)一把 
    """]}
    start_time = datetime.now()
    print(f"start_generate_each video time=={start_time}")
    read_original_video_keyword(worddict)
    end_time = datetime.now()
    print(f"end_generate_each video time=={end_time}")
    print(f"time_last: {end_time - start_time}" )

    print("start concatenate_multiple_videos")
    for keyword in worddict.values():
        mp4_files = glob.glob(f'./{keyword}/*.mp4')
        if len(mp4_files) >1:
            to_combine_video_path = f"./{keyword}/concated_{keyword}.mp4"
            concatenate_multiple_videos(mp4_files[:3], f"./{keyword}/concated_{keyword}.mp4")
        else:
            to_combine_video_path = mp4_files[0]

        print("start combine text and video together")
        combine_text_video_together(to_combine_video_path, "速记核心单词", keyword_text[keyword][0], keyword_text[keyword][1], f"./{keyword}/final_{keyword}.mp4")
        print("finish combine text and video together")

