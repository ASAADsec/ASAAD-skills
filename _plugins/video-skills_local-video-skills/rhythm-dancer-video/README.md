# rhythm-dancer-video · 一张图做出会跳舞的角色 MV

[English](README.en.md)

给一张角色立绘，自动做出一支**角色在舞台上跟着音乐跳舞**的视频（1080p MP4）：

- 舞蹈交给 AI 视频模型生成（角色站在绿幕前跳舞）；
- 抠像、配乐、灯光、粒子、镜头、导出，全部由代码完成，并且都踩在鼓点上。

灵感来自 X 上的「Rhythm Girl」和「Claudia Explains: Euclid」这类视频，核心思路一句话：
**让 AI 去做它擅长的（跳舞），让代码去做它擅长的（抠像、节拍、灯光、渲染）。**

这是一个 Agent Skill（`SKILL.md` 格式），可以放进 Codex / Claude Code 等支持 skill 的工具里，
让 AI 按流程自动完成；也可以手动逐个运行脚本。

## 能做什么

- 定妆照 → 纯绿幕全身首帧
- 链式生成 30～40 秒连续舞蹈：每段视频以上一段的最后一帧开头，接缝自然，不会“重播”
- 从舞蹈动作里测出速度（BPM），在固定节拍上自动作一首完整的曲子（鼓、贝斯、和弦、琶音、主旋律、加花）
- 网页舞台实时抠像，光束、地面光环、粒子、镜头推拉全部跟着鼓点走
- 逐帧离线渲染，输出带音乐的 1080p MP4，和机器快慢无关

## 流程

| 步骤 | 脚本 | 作用 |
|---|---|---|
| 1 | `make_greenscreen.py` | 立绘 → 全身纯绿幕首帧（1 次图像编辑） |
| 2 | `chain_dance.py` | 链式生成多段舞蹈视频，每段一次视频生成 |
| 3 | `join_clips.py` | 拼成指定长度，并报告每个接缝是否有跳变 |
| 4 | `detect_tempo.py` | 从角色动作估算 BPM 和第一拍位置 |
| 5 | `compose_song.py` | 在节拍网格上作曲，同时输出 `cues.json`（每一下鼓点的时间） |
| 6 | `assets/stage-solo/index.html` | 极简舞台：人物居中，灯光粒子由 `cues.json` 驱动 |
| 7 | `render.mjs` | Playwright 逐帧渲染 + ffmpeg 合成 MP4 |

其他可选：`assets/stage/index.html`（带欧几里得节奏表盘和节奏轨道的 HUD 舞台）、
`compose_beat.py`（欧几里得鼓型）、`choreo_skeleton.py` + `skeleton_prompts.py`（代码编舞转成分秒动作提示词）、
`voice_on_beat.py`（本地 TTS 台词按拍点摆放）。

## 视频模型

不绑定特定模型。默认后端是 [muse2api](https://github.com/czg86389-hub/muse2api)，
换成其他模型只需满足：

1. 图生视频，能用指定图片作首帧或角色参考（否则多段之间人物会走样、接不上）；
2. 单段至少 5 秒，全身入镜、固定机位、能保持纯绿背景；
3. 能拿到 mp4 文件。

用 `chain_dance.py --generator '你的命令 {first} {prompt_file} {out}'` 接入即可，其余步骤不变。
模型不需要懂节拍——节拍由音乐和舞台负责。

## 环境要求

- `ffmpeg`；Python 3.9+，装好 `numpy`、`scipy`、`opencv-python`
- Node 18+，在 `scripts/` 里运行一次 `npm i`（安装 Playwright；如果本机已有 Playwright 的 Chromium 缓存会直接复用）
- 使用 muse2api 时设置 `MUSE2API_BASE` 和 `MUSE2API_KEY`（或用 `MUSE2API_ENV` 指向含 `MUSE2API_KEY=` 的 `.env`）。密钥不会被打印。

## 快速上手

```bash
cd scripts && npm i && cd ..
python3 scripts/new_stage.py out/stage
cp assets/stage-solo/index.html out/stage/index.html

# 1. 立绘 -> 绿幕首帧（--look 用英文简述外观，用来锁定角色）
python3 scripts/make_greenscreen.py ref.png out/stage/poster.png --look "外观描述"

# 2. 链式生成 4 段舞蹈（每个 --move 是一段的编舞）
python3 scripts/chain_dance.py out/stage/poster.png out/clips --look "外观描述" \
  --move "starts a cute idol dance" --move "bigger steps and arm waves" \
  --move "spins and jumps" --move "turns to camera and holds an ending pose"

# 3. 拼接成 36 秒
python3 scripts/join_clips.py out/clips/clips.json out/stage/dancer.mp4 --length 36

# 4-5. 测速 + 作曲
python3 scripts/detect_tempo.py out/stage/dancer.mp4 out/stage/tempo.json
python3 scripts/compose_song.py out/stage

# 6-7. 渲染成片
node scripts/render.mjs out/stage out/final.mp4
```

预览舞台要用 HTTP 打开（在舞台目录运行 `python3 -m http.server`），直接双击 `file://` 打开时浏览器会拦截 WebGL 读取视频。

## 踩坑经验

- **不要为了卡点去变速、倒放舞蹈**：拍子是对上了，但动作一顿一顿的。舞蹈保持原速，卡点交给音乐和灯光。
- **鼓点必须在固定节拍上**：直接把鼓点放在动作峰值上，间隔忽长忽短，听起来就是噪音。
- **片尾推镜要剪掉**：视频模型常在片段结尾突然推近到脸部特写，拼接前按帧检测并裁掉。
- **首帧用 JSON 传**：某些后端用表单上传首帧时会生成完全不同的角色。
- 更多后端和渲染问题见 `references/pitfalls.md`。

## 目录结构

```text
SKILL.md            给 AI 读的完整流程与约束
scripts/            所有步骤脚本
assets/stage-solo/  极简舞台模板（推荐）
assets/stage/       HUD 舞台模板（欧几里得节奏表盘）
references/         舞台配置字段说明、排障手册
```

## 许可

MIT。你放进来的角色形象有自己的授权（比如不可商用、需要署名），发布前请自行确认。
