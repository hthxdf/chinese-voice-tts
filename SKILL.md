---
name: chinese-voice-tts
version: 1.0.0
description: >
  中文语音合成（旁白配音）。用微软 Edge 在线语音把中文文本合成 MP3，
  免费、无需注册、无需 API key。默认普通话女声晓晓（zh-CN-XiaoxiaoNeural），
  温暖自然，适合短剧旁白、书单视频配音、朗读。
  当用户说“配音”“旁白”“朗读”“念出来”“中文语音”“TTS”时使用本 skill。
---

# 中文语音合成 Skill

## 依赖

```sh
pip install edge-tts
```

需要联网（调用微软 Edge 在线语音接口）。无账号、无费用、无配置。

## 用法

```sh
# 默认女声晓晓，念一句
python3 scripts/tts.py "河在天亮之前先醒。先醒的，其实还有巢。" -o narration.mp3

# 指定音色、语速（旁白建议 -5% 到 -10%，更沉稳）
python3 scripts/tts.py --voice zh-CN-XiaoxiaoNeural --rate=-8% \
  --file narration.txt -o narration.mp3

# 同时输出逐词时间戳（对字幕用），生成 narration.mp3.words.json
python3 scripts/tts.py --file narration.txt -o narration.mp3 --timestamps

# 列出全部中文音色
python3 scripts/tts.py --list-voices
```

## 中文音色表

| 音色 ID | 性别 | 风格 | 适合 |
|---|---|---|---|
| `zh-CN-XiaoxiaoNeural` | 女 | 温暖自然 | **旁白默认**，讲故事 |
| `zh-CN-XiaoyiNeural` | 女 | 活泼轻快 | 年轻角色、轻快内容 |
| `zh-CN-YunxiNeural` | 男 | 温和有活力 | 男声旁白 |
| `zh-CN-YunjianNeural` | 男 | 激昂有力 | 预告、热血内容 |
| `zh-CN-YunyangNeural` | 男 | 专业可靠 | 新闻播报感 |
| `zh-CN-YunxiaNeural` | 男 | 少年感 | 少年角色 |
| `zh-CN-liaoning-XiaobeiNeural` | 女 | 东北话 | 方言趣味 |
| `zh-CN-shaanxi-XiaoniNeural` | 女 | 陕西话 | 方言趣味 |
| `zh-HK-HiuGaaiNeural` | 女 | 粤语 | 粤语内容 |
| `zh-TW-HsiaoChenNeural` | 女 | 台湾普通话 | 台湾腔内容 |

## 旁白写作要点

- 一句一个意思，短句优先；逗号停顿短，句号停顿长。
- 数字、年份写成汉字读法（如“二零二六年”），避免念错。
- 多音字先试念一句确认，错了换同音字或改说法。
- 长旁白按场次拆成多个文件合成，再用 ffmpeg 拼接，方便对画面。
- 合成后用 `--timestamps` 的逐词时间对字幕，不要估算时间。

## 输出

MP3，24 kHz。脚本打印 JSON：`{"audio_file": ..., "voice": ..., "chars": ...}`。

## 环境注意（2026-12-11 实测）

- 脚本会自动读 `https_proxy` 等代理环境变量，并用 `SSL_CERT_FILE`
  指向的系统 CA 包验证证书。
- 若所在机器的代理拦截 WebSocket 握手（报 `Invalid connection header`），
  换一台没有中间人代理的机器跑即可。实测 InstaBox 云电脑 taotao
  （`/data/chinese-voice-tts/.venv`）可正常合成，晓晓女声试念通过。
