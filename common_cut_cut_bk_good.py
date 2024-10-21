import os
from moviepy.video.io.VideoFileClip import VideoFileClip
import pysrt
from datetime import timedelta, datetime
from utils import *
import glob
import shutil

def format_time(time):
    return str(time)[:-3].replace('.', ',')  # Remove milliseconds and replace '.' with ','

def read_original_video_keyword(worddict):
    for key in worddict.keys():
        video_path = f"raw/{key}.mkv"
        srt_path = f"raw/{key}.srt"
        keywords = worddict[key]  # 要找的关键词
        # files_and_folders = os.listdir(output_path)
        # if os.listdir(output_path):
        #     for item in files_and_folders:
        #         item_path = os.path.join(output_path, item)
        #         if os.path.isfile(item_path) or os.path.islink(item_path):
        #             os.unlink(item_path)  # 删除文件或链接
        #         elif os.path.isdir(item_path):
        #             shutil.rmtree(item_path)  # 删除子文件夹及其内容
        for keyword in keywords:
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
    # worddict = {'S02E03': 'sneeze', 'S03E23': 'sneeze', 'S02E03': 'broom','S02E03': 'revenge','S08E21': 'revenge'}
    worddict = {'S02E03':['broom','sneeze']}
    # worddict = {'S02E03':['broom','sneeze'], 'S03E23':['hello', 'world']}
    keyword_text = {
'sneeze': ["sneeze [sniːz]",
""" 
v.打喷嚏
n.打喷嚏，喷嚏声
                   
妙记：我要打喷嚏，
撕(s)你(nee)纸(ze)用一下"""],

'broom': ["broom [bruːm]",
""" 
n.扫帚

妙记：我用扫帚扫地，
总是不(b)如(roo)母(m)亲扫的干净"""],

'revenge': ["revenge [rɪˈvendʒ]",
""" 
n.报复，报仇；
v.报复，报仇；

妙记：唐僧若(re)忘(ven)记(ge)承诺，
就会遭到老龟弄湿经书的报复！
"""],

                    }



    start_time = datetime.now()
    print(f"start_generate_each video time=={start_time}")
    read_original_video_keyword(worddict)
    end_time = datetime.now()
    print(f"end_generate_each video time=={end_time}")
    print(f"time_last: {end_time - start_time}" )

    print("start concatenate_multiple_videos")
    for keyword in [word for values in worddict.values() for word in values]:
        mp4_files = glob.glob(f'./{keyword}/*.mp4')
        if len(mp4_files) >1:
            to_combine_video_path = f"./{keyword}/concated_{keyword}.mp4"
            concatenate_multiple_videos(mp4_files[:3], f"./{keyword}/concated_{keyword}.mp4")
        else:
            to_combine_video_path = mp4_files[0]

        print("start combine text and video together")
        combine_text_video_together(to_combine_video_path, "速记核心单词", keyword_text[keyword][0], keyword_text[keyword][1], f"./{keyword}/final_{keyword}.mp4")
        print("finish combine text and video together")

