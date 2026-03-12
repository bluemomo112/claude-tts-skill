#!/usr/bin/env python3
"""
TTS Helper - F5-TTS 生成工具
支持单文件、批量、声音克隆等多种模式
"""

import sys
import os
from pathlib import Path
from datetime import datetime
from f5_tts_mlx.generate import generate

def generate_single(text, output_path=None, ref_audio=None, ref_text=None):
    """生成单个音频文件"""
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"output_{timestamp}.wav"

    print(f"正在生成: {output_path}")

    kwargs = {
        "generation_text": text,
        "output_path": output_path
    }

    if ref_audio and ref_text:
        kwargs["ref_audio_path"] = ref_audio
        kwargs["ref_audio_text"] = ref_text

    generate(**kwargs)

    # 获取文件信息
    size = os.path.getsize(output_path)
    size_mb = size / (1024 * 1024)

    print(f"✓ 完成: {output_path} ({size_mb:.2f}MB)")
    return output_path

def generate_batch(texts, output_dir="segments", prefix="segment"):
    """批量生成多个音频文件"""
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)

    files = []
    for i, text in enumerate(texts, 1):
        output_path = output_dir / f"{prefix}_{i:02d}.wav"
        print(f"\n[{i}/{len(texts)}] 生成: {output_path}")
        generate(generation_text=text, output_path=str(output_path))
        files.append(str(output_path))
        print(f"✓ 完成")

    print(f"\n总计生成 {len(files)} 个文件")
    return files

def generate_from_file(file_path, output_path=None, split_by="paragraph"):
    """从文件读取并生成音频"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    if split_by == "paragraph":
        # 按段落分割
        paragraphs = [p.strip() for p in content.split('\n\n') if p.strip()]
        if len(paragraphs) > 1:
            print(f"检测到 {len(paragraphs)} 个段落")
            response = input("生成单个文件还是分段？(single/batch) [single]: ").strip().lower()
            if response == "batch":
                return generate_batch(paragraphs)

    # 生成单个文件
    if output_path is None:
        base_name = Path(file_path).stem
        output_path = f"{base_name}_audio.wav"

    return generate_single(content, output_path)

def main():
    if len(sys.argv) < 2:
        print("""
TTS Helper - 使用方法:

1. 直接文本:
   python3 tts_helper.py "你的文本内容"
   python3 tts_helper.py "你的文本内容" output.wav

2. 从文件读取:
   python3 tts_helper.py -f script.txt
   python3 tts_helper.py -f script.txt output.wav

3. 批量生成:
   python3 tts_helper.py -b "文本1" "文本2" "文本3"

4. 声音克隆:
   python3 tts_helper.py -v voice.wav "样本文字" "要生成的文本"
        """)
        sys.exit(1)

    # 从文件读取
    if sys.argv[1] == '-f':
        file_path = sys.argv[2]
        output_path = sys.argv[3] if len(sys.argv) > 3 else None
        result = generate_from_file(file_path, output_path)

    # 批量生成
    elif sys.argv[1] == '-b':
        texts = sys.argv[2:]
        result = generate_batch(texts)

    # 声音克隆
    elif sys.argv[1] == '-v':
        if len(sys.argv) < 5:
            print("错误: 声音克隆需要 4 个参数")
            print("用法: tts_helper.py -v <voice.wav> <样本文字> <要生成的文本> [output.wav]")
            sys.exit(1)
        ref_audio = sys.argv[2]
        ref_text = sys.argv[3]
        text = sys.argv[4]
        output_path = sys.argv[5] if len(sys.argv) > 5 else None
        result = generate_single(text, output_path, ref_audio, ref_text)

    # 直接文本
    else:
        text = sys.argv[1]
        output_path = sys.argv[2] if len(sys.argv) > 2 else None
        result = generate_single(text, output_path)

    # 播放
    if isinstance(result, str):
        print(f"\n播放: afplay {result}")
        os.system(f"afplay {result}")
    elif isinstance(result, list):
        print(f"\n播放全部: afplay {' '.join(result)}")

if __name__ == "__main__":
    main()
