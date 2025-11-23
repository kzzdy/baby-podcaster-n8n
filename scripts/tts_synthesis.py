#!/usr/bin/env python3
"""
语音合成脚本 - 支持多种 TTS 服务
优先使用免费的 Edge TTS，备选 Azure/阿里云
"""
import os
import sys
import argparse
from pathlib import Path

def edge_tts_synthesis(text, output_file):
    """使用 Edge TTS（完全免费）"""
    import edge_tts
    import asyncio
    
    async def _synthesis():
        # 使用中文女童声音
        voice = "zh-CN-XiaoxiaoNeural"  # 温柔女声
        # voice = "zh-CN-YunxiNeural"  # 男童声
        
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(output_file)
    
    asyncio.run(_synthesis())
    print(f"✓ Edge TTS 合成完成: {output_file}")

def azure_tts_synthesis(text, output_file):
    """使用 Azure TTS（有免费额度）"""
    import azure.cognitiveservices.speech as speechsdk
    
    speech_config = speechsdk.SpeechConfig(
        subscription=os.getenv('AZURE_TTS_KEY'),
        region=os.getenv('AZURE_TTS_REGION')
    )
    
    # 使用儿童音色
    speech_config.speech_synthesis_voice_name = 'zh-CN-XiaoxiaoNeural'
    
    audio_config = speechsdk.audio.AudioOutputConfig(filename=output_file)
    synthesizer = speechsdk.SpeechSynthesizer(
        speech_config=speech_config,
        audio_config=audio_config
    )
    
    result = synthesizer.speak_text_async(text).get()
    
    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        print(f"✓ Azure TTS 合成完成: {output_file}")
    else:
        raise Exception(f"Azure TTS 失败: {result.reason}")

def main():
    parser = argparse.ArgumentParser(description='语音合成')
    parser.add_argument('--text', required=True, help='要合成的文本')
    parser.add_argument('--output', required=True, help='输出音频文件路径')
    parser.add_argument('--service', default='edge', choices=['edge', 'azure', 'aliyun'])
    
    args = parser.parse_args()
    
    # 确保输出目录存在
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    
    # 根据配置选择 TTS 服务
    if args.service == 'edge' or os.getenv('USE_EDGE_TTS') == 'true':
        edge_tts_synthesis(args.text, args.output)
    elif args.service == 'azure':
        azure_tts_synthesis(args.text, args.output)
    else:
        print("暂不支持该 TTS 服务")
        sys.exit(1)

if __name__ == '__main__':
    main()
