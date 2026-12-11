# chinese-voice-tts

中文语音合成 skill：用微软 Edge 在线语音把中文文本合成 MP3，
免费、无需注册、无需 API key。默认普通话女声晓晓
（`zh-CN-XiaoxiaoNeural`），温暖自然，适合短剧旁白、视频配音、朗读。

## 安装

```sh
pip install edge-tts
```

需要联网。无账号、无费用。

## 用法

```sh
# 默认女声，念一句
python3 scripts/tts.py "河在天亮之前先醒。先醒的，其实还有巢。" -o narration.mp3

# 从文件合成旁白，语速放慢一点更沉稳，并输出逐词时间戳对字幕
python3 scripts/tts.py --voice zh-CN-XiaoxiaoNeural --rate=-8% \
  --file narration.txt -o narration.mp3 --timestamps

# 列出全部中文音色
python3 scripts/tts.py --list-voices
```

音色表和旁白写作要点见 [SKILL.md](SKILL.md)。

## 说明

- 本 skill 为原创编写，底层调用公开的 `edge-tts` Python 包
  （微软 Edge 浏览器在线语音接口）。
- 输出 MP3，24 kHz。
- 许可证：MIT（本仓库代码）。语音服务本身的使用请遵守微软相关条款。
