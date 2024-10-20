import os
from moviepy.video.io.VideoFileClip import VideoFileClip
import pysrt
from datetime import timedelta, datetime

def format_time(time):
    return str(time)[:-3].replace('.', ',')  # Remove milliseconds and replace '.' with ','

def read_original_video_keyword(worddict):
    for key in worddict.keys():
        video_path = f"raw/{key}.mkv"
        srt_path = f"raw/{key}.srt"
        keyword = worddict[key]  # 要找的关键词
        output_path = f"./"

        # 加载视频和字幕文件
        video = VideoFileClip(video_path)
        subtitles = pysrt.open(srt_path, encoding='gbk')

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
                clip = video.subclip(start_time, end_time)
                without_movie_path = os.path.join(output_path, f"{keyword}.mp4")
                clip.write_videofile(without_movie_path)
                clip.close()  # Close the clip to release resources

                # 生成包含关键词片段的SRT文件
                clip_srt_path = os.path.join(output_path, f"{keyword}.srt")
                clip_start_time = timedelta(hours=subtitle.start.hours, minutes=subtitle.start.minutes,
                                            seconds=subtitle.start.seconds, milliseconds=subtitle.start.milliseconds)

                # Adjusted subtitles for the new clip
                with open(clip_srt_path, 'w', encoding='utf-8') as f:
                    start = "00:00:00,000"
                    end = format_time(timedelta(seconds=end_time - start_time))
                    styled_text = subtitle.text.replace(keyword, f"<font color='red'>{keyword}</font>")
                    f.write(f"1\n{start} --> {end}\n{styled_text}\n")

                # 使用ffmpeg将字幕嵌入视频并高亮显示关键词
                timestamp = datetime.now().strftime("%H%M%S")
                final_output_path = os.path.join(output_path, f"{keyword}_{timestamp}.mp4")
                os.system(f'ffmpeg -i "{without_movie_path}" -vf "subtitles={clip_srt_path}:force_style=\'FontName=Arial,FontSize=24\'" "{final_output_path}"')

                # Clean up temporary files
                os.remove(without_movie_path)
                os.remove(clip_srt_path)
                break
        video.close()  # Close the video file to release resources

if __name__ == '__main__':
    # worddict = {'S03E23': 'conquer', 'S09E16': 'economy', 'S07E04': 'lame', 'S08E09': 'lame'}
    # worddict = {'S03E23': 'conquer', 'S09E16': 'economy'}
    worddict = {'S08E09': 'lame'}
    start_time = datetime.now()
    print(f"start_time=={start_time}")
    read_original_video_keyword(worddict)
    end_time = datetime.now()
    print(f"end_time=={end_time}")
    print(f"time_last: {end_time - start_time}")
