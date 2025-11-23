#!/usr/bin/env python3
"""
视频合成脚本 - 使用 FFmpeg 将音频和图像合成视频
支持添加字幕、背景音乐、转场效果
"""
import os
import sys
import argparse
import subprocess
from pathlib import Path

def compose_video(audio_file, image_file, output_file, duration=None):
    """
    使用 FFmpeg 合成视频
    
    参数:
        audio_file: 音频文件路径
        image_file: 图像文件路径
        output_file: 输出视频文件路径
        duration: 视频时长（秒），如果为 None 则使用音频时长
    """
    
    # 确保输出目录存在
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    
    # 基础 FFmpeg 命令
    cmd = [
        'ffmpeg',
        '-loop', '1',  # 循环图像
        '-i', image_file,  # 输入图像
        '-i', audio_file,  # 输入音频
        '-c:v', 'libx264',  # 视频编码器
        '-tune', 'stillimage',  # 优化静态图像
        '-c:a', 'aac',  # 音频编码器
        '-b:a', '192k',  # 音频比特率
        '-pix_fmt', 'yuv420p',  # 像素格式（兼容性好）
        '-shortest',  # 使用最短的输入时长
        '-y',  # 覆盖输出文件
    ]
    
    # 添加视频滤镜：缩放、添加模糊背景
    vf_filters = [
        "scale=1080:1920:force_original_aspect_ratio=decrease",  # 竖屏尺寸
        "pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=white",  # 居中填充
    ]
    
    cmd.extend(['-vf', ','.join(vf_filters)])
    
    if duration:
        cmd.extend(['-t', str(duration)])
    
    cmd.append(output_file)
    
    # 执行 FFmpeg
    try:
        result = subprocess.run(
            cmd,
            check=True,
            capture_output=True,
            text=True
        )
        print(f"✓ 视频合成完成: {output_file}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ FFmpeg 错误: {e.stderr}")
        return False

def add_subtitle(video_file, subtitle_text, output_file):
    """添加字幕到视频"""
    
    # 创建临时字幕文件
    srt_file = video_file.replace('.mp4', '.srt')
    with open(srt_file, 'w', encoding='utf-8') as f:
        f.write("1\n")
        f.write("00:00:00,000 --> 00:00:10,000\n")
        f.write(f"{subtitle_text}\n")
    
    cmd = [
        'ffmpeg',
        '-i', video_file,
        '-vf', f"subtitles={srt_file}:force_style='FontSize=24,PrimaryColour=&H00FFFFFF'",
        '-c:a', 'copy',
        '-y',
        output_file
    ]
    
    subprocess.run(cmd, check=True)
    os.remove(srt_file)
    print(f"✓ 字幕添加完成: {output_file}")

def main():
    parser = argparse.ArgumentParser(description='视频合成')
    parser.add_argument('--audio', required=True, help='音频文件路径')
    parser.add_argument('--image', required=True, help='图像文件路径')
    parser.add_argument('--output', required=True, help='输出视频文件路径')
    parser.add_argument('--duration', type=int, help='视频时长（秒）')
    parser.add_argument('--subtitle', help='字幕文本')
    
    args = parser.parse_args()
    
    # 检查输入文件
    if not os.path.exists(args.audio):
        print(f"✗ 音频文件不存在: {args.audio}")
        sys.exit(1)
    
    if not os.path.exists(args.image):
        print(f"✗ 图像文件不存在: {args.image}")
        sys.exit(1)
    
    # 合成视频
    success = compose_video(args.audio, args.image, args.output, args.duration)
    
    if not success:
        sys.exit(1)
    
    # 如果需要添加字幕
    if args.subtitle:
        temp_output = args.output.replace('.mp4', '_temp.mp4')
        os.rename(args.output, temp_output)
        add_subtitle(temp_output, args.subtitle, args.output)
        os.remove(temp_output)

if __name__ == '__main__':
    main()
