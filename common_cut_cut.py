import os
from moviepy.video.io.VideoFileClip import VideoFileClip
import pysrt
from datetime import timedelta, datetime

def format_time(time):
    return str(time)[:-3].replace('.', ',')  # 去掉毫秒并替换'.'为','

def read_original_video_keyword(worddict):
    for key in worddict.keys():
        video_path = f"raw/{key}.mkv"
        srt_path = f"raw/{key}.srt"
        keyword = worddict[key]  # 要找的关键词
        output_path = f"./"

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
                clip = video.subclip(start_time, end_time)
                without_movie_path = os.path.join(output_path, f"{keyword}.mp4")
                clip.write_videofile(without_movie_path)
                clip.close()  # 关闭剪辑释放资源

                # 生成包含关键词片段的SRT文件
                clip_srt_path = os.path.join(output_path, f"{keyword}.srt")
                clip_start_time = timedelta(hours=subtitle.start.hours, minutes=subtitle.start.minutes,
                                            seconds=subtitle.start.seconds, milliseconds=subtitle.start.milliseconds)

                # 调整后的字幕文件
                with open(clip_srt_path, 'w', encoding='utf-8') as f:
                    start = "00:00:00,000"
                    end = format_time(timedelta(seconds=end_time - start_time))
                    f.write(f"1\n{start} --> {end}\n{subtitle.text}\n")

                # 使用ffmpeg将字幕嵌入视频并高亮显示关键词
                timestamp = datetime.now().strftime("%H%M%S")
                final_output_path = os.path.join(output_path, f"{keyword}_{timestamp}.mp4")
                font_path = "C:\\Windows\\Fonts\\Arial"  # 指定字体文件路径
                ffmpeg_cmd = f'set FONTCONFIG_FILE=C:\\cygwin64\\etc\\fonts\\fonts.conf && ffmpeg -i "{without_movie_path}" -vf "subtitles={clip_srt_path},drawtext=fontfile=\'{font_path}\':text=\'{keyword}\':fontcolor=red:fontsize=24:x=(w-text_w)/2+100:y=h-100" -c:a copy "{final_output_path}"'

                print(ffmpeg_cmd)
                os.system(ffmpeg_cmd)

                # 清理临时文件
                # os.remove(without_movie_path)
                # os.remove(clip_srt_path)
                break
        video.close()  # 关闭视频文件释放资源

if __name__ == '__main__':
    worddict = {'S08E09': 'lame'}
    start_time = datetime.now()
    print(f"start_time=={start_time}")
    read_original_video_keyword(worddict)
    end_time = datetime.now()
    print(f"end_time=={end_time}")
    print(f"time_last: {end_time - start_time}")
