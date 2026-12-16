# 重建《清华印象》第二版

所有命令都从仓库根目录执行。保留第一版的脚本、单音和字体，尤其是 `grove.py`、`qingju.py`、`device.py`、`samples/` 和 `fonts/`。工作目录默认为 `work/second/`，可用 `--work` 改到空间充足的磁盘。下载仓库后建模、渲染、混音和导览无需访问实景站点。

## 环境

制作时使用 Linux x86-64、Blender 5.2.6 LTS 的 Cycles、CUDA、CPython 3.12 和 FFmpeg 7.0.2。Blender 内置 Python 负责建场，外部 Python 负责剪辑、声音和导览。采用 Bash，FFmpeg 应含 libx264、prores_ks、AAC。以下默认 `blender` 在 PATH 中，若有多个版本可给 render.py 指定 `--blender /path/to/blender`。可用 `--python /path/to/python` 指定后期解释器或本机启动脚本。CPU 可直接运行，CUDA 只在有相应设备和驱动时使用。

```sh
python3 -m venv work/venv
source work/venv/bin/activate
python -m pip install -r requirements.txt
blender --version
ffmpeg -version
python v2/timeline.py
```

默认的完整制作会保留 4K 摄影原帧、两套调色序列和两个视频。建议预留 145 GiB 以上，重新打包、导览和任意数量的试片另计。本片使用 11 GiB 显存的空闲 RTX 2080 Ti 各自处理不同帧段，CPU 做 Open Image Denoise 和后期。单卡也可依次执行。多卡渲染时每个进程用 `CUDA_VISIBLE_DEVICES` 选择空闲卡，各自指定不重叠的帧段。

## 先做一帧

```sh
python v2/render.py render marker --draft --samples 2 --start 1 --end 2
python v2/render.py view ride --draft --stations north fourth reversepark
python v2/render.py score
```

在 `work/second/draft/camera/marker_0001.png` 检查刻石。第二行输出到同级 `views/`，按镜头选场景，在场景中换机位。第三行输出 `production/Impressions.wav` 和五条同步分轨。定剪为 1,288 帧，音频每声道 2,576,000 个采样。若想完整试片，执行 `python v2/render.py all --draft --device CUDA`。先移走上面主动改过采样数的试帧，或另指定一处 `--work`。试片为 960 × 540、8 samples/px，和正式项目分开。

## 自由查看街区

```sh
for region in historic teaching electronics
do
  blender -b --factory-startup --disable-autoexec --python-exit-code 5 \
    -P v2/visit.py -- "$region" work/tour
done
blender work/tour/teaching.blend
```

每份 .blend 附一份 .tsv，给出相机位置、目标点和焦距。站点按时间线标记排好。在 Blender 里按左右键或直接跳帧，数字键盘 0 切换到相机，F12 看当前站点。要离开相机，可进透视视图，用 Blender 的步行导航或自由观察。场景使用米制。静态模型保留全区及已打包图像，关闭风动、景深拉焦与运动快门。模型中的路面、楼梯和门洞可从任意方向查看。远楼为估建体量，室内只做了入镜和回望所需的空间，未设人物碰撞或行走限制。

| 文件 | 机位 | 建议先看的标记 |
|---|---:|---|
| historic.blend | 30 | 1–5 过门和西向岔路，13–15 日晷三面，24–28 柱廊至门内回望 |
| teaching.blend | 49 | 1–10 文图台地，17–18 原地转身，22–32 三教，41–46 六教 B 区 |
| electronics.blend | 21 | 4–7 刻石，10–16 入口和铭牌，18–21 内院 |

也可将 100 台固定相机渲染为离线浏览册，脚本把图片嵌在单个文件内。下面用 CPU，可将 DEVICE 改为 CUDA。每个场景可在最后再跟三个整数，分别指定本区首帧、结束帧和步长，结束帧不包含在内。导览从 1 开始计数，短片从 0 开始计数。

```sh
for region in historic teaching electronics
do
  DEVICE=CPU blender -b --factory-startup --disable-autoexec "work/tour/$region.blend" \
    --python-exit-code 5 -P device.py -P v2/plates.py -- work/tour
done
python v2/album.py work/tour work/Tsinghua-Walk.html
```

已生成的[百处回望](Tsinghua-Walk.html)下载后用浏览器打开即可。支持左右方向键、按区域切换、点图放大和回看配对机位。链接末尾加 `#47` 会直达学堂路西望。部分方向的植物细节会随不同场景的近景范围发生变化。

## 动画及静帧

```sh
python v2/render.py pack
python v2/render.py render dial --packed --device CUDA --start 0 --end 38
python v2/render.py all --packed --device CUDA --threads 4 --workers 3
```

第一行生成 14 个带相机关键帧、风场和素材的场景，在 `work/second/production/sets/`。每场的原始出入点以 [timeline.py](timeline.py) 为准。前后各多一格用于快门外推，导出时只取 0 至镜头长度减一。第二行示范只取日晷开头 38 帧。第三行自动补齐其余镜头、合成配乐、调色和编码。也可从空目录直接 `python v2/render.py all --device CUDA`，逐镜建场后立即渲染。

单独重做后期或摄影静帧时可执行以下命令。

```sh
python v2/render.py print --width 1920
python v2/render.py encode --width 1920 --threads 12
python v2/render.py print --width 3840
python v2/render.py encode --width 3840 --threads 16
base=work/second/production
python v2/stills.py "$base/sets" work/photos work/gallery --device CUDA
bash v2/compare.sh "$base/Tsinghua-Impressions-II-4K.mov" \
  "$base/Tsinghua-Impressions-II.mp4" work/check
```

- `camera/` 中是 3840 × 2160 的 AgX 显示变换后 16 位 RGB PNG，尚未做影片色调和片尾。两套 `print-*` 均从这套原帧生成。HD 先做轻度低通，再面积缩小。
- `Tsinghua-Impressions-II.mp4` 为 H.264 High、BT.709、AAC 立体声，适合在线预览。`Tsinghua-Impressions-II-4K.mov` 为 ProRes 4444，无透明通道，交给编码器的是 10 位 4:4:4，音频为 24 位 PCM。两者均为逐行 24 fps。
- 静帧脚本从同一套带动画的场景取 18 个时刻，关闭运动模糊，88 采样、ACCURATE 预滤。生成原图、调色 16 位 PNG 及 4:4:4 JPEG。影片中相同时刻的动态模糊和颗粒与这些照片有区别。
- compare.sh 将母版降至 HD，同预览按帧比对，输出 SSIM、PSNR 和汇总。两个统计文件应各有 1,288 行。

### 重做和中断恢复

建场消耗较大，脚本会跳过已经落盘的摄影帧、调色帧和导览图片。生成中途若被打断，可以对同一个工作目录重新执行同一命令。换素材、相机、采样参数或时间线后，请换新工作目录或移走对应的旧 .blend、摄影帧及其两套调色帧。若改变镜头长度，需重建受影响的后续调色帧和配乐。机器、线程、驱动和编解码器版本都会影响像素与二进制结果。仓库校验表核实下载完整性。

## 检查下载

在仓库根目录用 `python v2/verify.py` 核对清单及两版电影中的第一版文件指纹，并实际解码第二版视频、声轨、4K 静帧和 100 张导览图片。只检查第二版媒体可用 `--media-only`。根目录的 `check.py` 和 `make.sh` 仍供第一版使用。
