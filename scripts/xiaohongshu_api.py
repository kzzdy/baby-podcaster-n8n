#!/usr/bin/env python3
"""
小红书自动发布脚本
使用 Web API 模拟发布（需要 Cookie）
"""
import os
import sys
import argparse
import requests
import json
import time
from pathlib import Path

class XiaohongshuPublisher:
    def __init__(self, cookie):
        self.cookie = cookie
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': os.getenv('XHS_USER_AGENT', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'),
            'Cookie': cookie,
            'Content-Type': 'application/json',
        })
        self.base_url = 'https://www.xiaohongshu.com'
    
    def upload_video(self, video_path):
        """上传视频文件"""
        print(f"正在上传视频: {video_path}")
        
        # 第一步：获取上传凭证
        upload_url = f"{self.base_url}/api/sns/v1/upload/file"
        
        with open(video_path, 'rb') as f:
            files = {'file': f}
            response = self.session.post(upload_url, files=files)
        
        if response.status_code != 200:
            raise Exception(f"视频上传失败: {response.text}")
        
        result = response.json()
        if result.get('success'):
            file_id = result['data']['file_id']
            print(f"✓ 视频上传成功，file_id: {file_id}")
            return file_id
        else:
            raise Exception(f"视频上传失败: {result}")
    
    def publish_note(self, title, content, video_id, tags=None):
        """发布笔记"""
        print(f"正在发布笔记: {title}")
        
        publish_url = f"{self.base_url}/api/sns/v2/note"
        
        # 构建发布数据
        note_data = {
            'title': title,
            'desc': content,
            'type': 'video',
            'video_id': video_id,
            'privacy': 0,  # 公开
            'post_loc': '',
        }
        
        # 添加标签
        if tags:
            note_data['hash_tag'] = [{'name': tag} for tag in tags]
        
        response = self.session.post(publish_url, json=note_data)
        
        if response.status_code != 200:
            raise Exception(f"笔记发布失败: {response.text}")
        
        result = response.json()
        if result.get('success'):
            note_id = result['data']['note_id']
            note_url = f"https://www.xiaohongshu.com/explore/{note_id}"
            print(f"✓ 笔记发布成功！")
            print(f"  链接: {note_url}")
            return note_id, note_url
        else:
            raise Exception(f"笔记发布失败: {result}")

def main():
    parser = argparse.ArgumentParser(description='小红书自动发布')
    parser.add_argument('--video', required=True, help='视频文件路径')
    parser.add_argument('--title', required=True, help='笔记标题')
    parser.add_argument('--content', help='笔记内容描述')
    parser.add_argument('--tags', help='标签，逗号分隔')
    
    args = parser.parse_args()
    
    # 检查视频文件
    if not os.path.exists(args.video):
        print(f"✗ 视频文件不存在: {args.video}")
        sys.exit(1)
    
    # 获取 Cookie
    cookie = os.getenv('XHS_COOKIE')
    if not cookie:
        print("✗ 请设置 XHS_COOKIE 环境变量")
        sys.exit(1)
    
    # 解析标签
    tags = args.tags.split(',') if args.tags else []
    
    # 发布到小红书
    try:
        publisher = XiaohongshuPublisher(cookie)
        
        # 上传视频
        video_id = publisher.upload_video(args.video)
        
        # 等待视频处理
        print("等待视频处理...")
        time.sleep(5)
        
        # 发布笔记
        content = args.content or args.title
        note_id, note_url = publisher.publish_note(
            args.title,
            content,
            video_id,
            tags
        )
        
        # 输出结果（供 n8n 使用）
        result = {
            'success': True,
            'note_id': note_id,
            'note_url': note_url,
            'video_path': args.video
        }
        print(json.dumps(result, ensure_ascii=False))
        
    except Exception as e:
        print(f"✗ 发布失败: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
