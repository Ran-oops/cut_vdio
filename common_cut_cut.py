import os
from moviepy.video.io.VideoFileClip import VideoFileClip
import pysrt
from datetime import timedelta, datetime

def format_time(time):
    return str(time)[:-3].replace('.', ',')

def read_original_video_keyword(worddict):
    for key in worddict.keys():
        video_path = f"raw/{key}.mkv"
        srt_path = f"raw/{key}.srt"
        keyword = worddict[key]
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
                clip.close()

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
                fontconfig_path = r"C:\cygwin64\etc\fonts\fonts.conf"  # 调整这个路径到你的fonts.conf
                # highlight_keyword = f"drawtext=text='{keyword}':start_number=1:fontcolor=red:fontsize=24:box=1:boxcolor=black@0.5:boxborderw=5:x=(w-text_w)/2:y=(h-text_h-line_h)/2"
                highlight_keyword = f"drawtext=text='{keyword}':start_number=1:fontcolor=red:fontsize=24:box=1:boxcolor=black@0.5:boxborderw=5:x=(w-text_w)/2:y=(h-text_h-line_h)/2"

                print(f'set FONTCONFIG_FILE={fontconfig_path} &&  ffmpeg -i "{without_movie_path}" -vf "subtitles={clip_srt_path}, {highlight_keyword}" "{final_output_path}"')
                os.system(f'set FONTCONFIG_FILE={fontconfig_path} &&  ffmpeg -i "{without_movie_path}" -vf "subtitles={clip_srt_path}, {highlight_keyword}" "{final_output_path}"')


                # print(f'set FONTCONFIG_FILE={fontconfig_path} && ffmpeg -i "{without_movie_path}" -vf "subtitles={clip_srt_path}" "{final_output_path}"')
                # os.system(f'set FONTCONFIG_FILE={fontconfig_path} && ffmpeg -i "{without_movie_path}" -vf "subtitles={clip_srt_path}" "{final_output_path}"')

                # 清理临时文件
                # os.remove(without_movie_path)
                # os.remove(clip_srt_path)
                break
        video.close()



if __name__ == '__main__':
    # worddict = {'S03E23': 'conquer', 'S09E16': 'economy', 'S07E04': 'lame', 'S08E09': 'lame'}
    worddict = {'S08E09': 'lame'}
    start_time = datetime.now()
    print(f"start_time=={start_time}")
    read_original_video_keyword(worddict)
    end_time = datetime.now()
    print(f"end_time=={end_time}")
    print(f"time_last: {end_time - start_time}")
