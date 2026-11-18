# 排障与已知限制

## muse2api（默认后端专有；换模型时跳过本节）

| 现象 | 处理 |
|---|---|
| `502 提示词未成功送达后端` | 多半账号周额度 100%。查 `GET /admin/accounts` 的 `quota.weekly_used_pct`；换号或等重置。 |
| 生成了另一个角色（发色/服装全变） | 首帧没生效。只用 JSON `reference_image`，并在提示词里写明外观（`--look`）。 |
| `模型未生成媒体，仅返回文本` | 偶发，重试即可（`muse_client.video` 自动重试 3 次）。 |
| `muse.ai 页面加载超时（未出现聊天输入框）` | 服务端浏览器卡死，重试无用，脚本会直接退出。重启服务器上的 muse2api 后重跑，已完成 clip 会复用。 |
| `/admin/accounts/{id}/test` 返回 ok=True | 会话有效；`quota.weekly_used_pct` 是当时抓取的值，迁移后的缓存可能是旧数。 |
| 导号 | 用户提供浏览器 Cookie 表格（制表符分隔，至少含 `hatch_sess` `hatch_gw` `hatch_vml` `hatch_native_auth_device`）时，解析成 `{name: value}` POST `/admin/accounts`，不要回显值；导完提醒用户删除含 Cookie 的文件。 |

## 舞蹈与卡点

- 视频模型的舞蹈没有稳定 BPM（实测与 120BPM 网格的偏差≈随机）。不要指望舞蹈本身踩点；想更贴合时可调 `bpm` 接近舞蹈自然律动，或在编舞提示里写 "on the beat"。
- 曾试过把动作停顿点重排到底鼓上（变速 0.4–1.8×、正反放、帧混合）：卡点准但卡顿、倒放时头发逆飘、慢放有残影。用户明确否定，不要再用。
- 10 秒素材原速循环的最佳循环点接缝仍有约 2.9× 正常帧差，肉眼可见 —— 所以用链式生成而不是循环。
- 链式接缝实测约 0.3× 正常帧差，加 3 帧 crossfade 后不可见。
- 大幅动作（张翅、转圈）可能超出原视频画幅，被裁成直边；编舞提示里写 "keep wings and tail inside the frame" 可缓解。

## 抠像

- shader：`greenness = g - max(r,b)`，alpha = 1 - smoothstep(.10,.30)；暗绿保留部分 alpha 作为影子；去溢色把 g 拉回 max(r,b)。
- 半透明翅膀/白裙边缘偏绿时，适当提高 smoothstep 下限，或把 despill 系数从 .92 调到 1.0。

## 导出

- `file://` 打开会因跨域无法把视频上传到 WebGL，必须经 HTTP。
- npm 的 playwright 版本与缓存浏览器 revision 不一致时会报 Executable doesn't exist；`render.mjs` 自动找缓存里任一 chromium，不要为此 `playwright install`。
- 后台 `python -m http.server` 可能被会话回收；`render.mjs` 自带静态服务，不依赖外部端口。
- 音频峰值可能到 0 dB，`render.mjs` 已加 `alimiter=limit=0.89`。
