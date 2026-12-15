# 从源代码构建

本片由四个独立的 Blender 布景和六个连续运动镜头构成。运行脚本即可建立几何、材质、灯光和摄影机。字体与实际使用的乐器采样随仓库提供，构建时不访问网络。

## 工具

本次使用 Blender 5.2.6 LTS、Cycles CUDA、CPU Open Image Denoise、Python 3.12 和 FFmpeg 7.0.2（libx264、AAC）。在独立 Python 环境安装 [requirements.txt](requirements.txt)。Blender 的脚本使用其内置 Python。以下命令在仓库根目录、Bash 环境执行。窗口渲染和场景预览请使用空的 Blender 进程，脚本会移除启动文件中的默认对象。

```bash
python3 -m venv work/venv
source work/venv/bin/activate
python3 -m pip install -r requirements.txt
export BLENDER=/path/to/blender
export DEVICE=CUDA
export CUDA_VISIBLE_DEVICES=0
./make.sh all
```

将 BLENDER 改为实际的 Blender 可执行文件路径，已在 PATH 中时可以省略。省略 DEVICE 时使用 CPU。工作目录默认为仓库下的 work，可用 WORK 指定其他路径。PYTHON 可指向单独的 Python 3.12。THREADS 设置每个 Blender 进程使用的线程数。用新的工作目录进行不同版本的比较，序列渲染和调色会跳过已经存在的文件。全流程需要为原始和调色 PNG 序列预留约 10 GB 空间，耗时随硬件而变。

| 命令 | 输出 |
| --- | --- |
| `./make.sh scenes` | work/frames 下的四个可编辑 .blend 文件，包含摄影机关键帧及所用的嵌入字体。仅在需要编辑工程时运行 |
| `./make.sh render` | work/frames 下从本地第 0 帧编号的四组 1920 × 1080 PNG，共 972 帧 |
| `./make.sh score` | work/sound.wav，48 kHz 双声道 |
| `./make.sh grade` | work/print/0000.png 到 1067.png，包含 96 帧双语片名 |
| `./make.sh encode` | work/Tsinghua-Impressions.mp4，H.264 High、AAC、24 fps |
| `./make.sh all` | 顺序执行 render、score、grade、encode |

## 先试一帧

```bash
OUT="$PWD/work/test" PCT=50 SPP=4 "$BLENDER" -b --factory-startup -t 4 --python-exit-code 5 -P device.py -P shoot.py -- ride 0.4 5.5 6.9 10 12.46
```

预览参数以秒为单位，默认分辨率 42%，3 个采样，静态相机。正片以帧为单位，启用运动模糊。gate、library、ride、rohm 的采样数分别是 10、8、14、10。骑行段的快门长度为 0.42 帧，其他段为 0.35 帧。门楼和骑行段分别在本地第 216、180 帧切镜，切点两侧另设关键帧，避免相机在曝光期间跨越切点。AgX 中高反差输出后，finish.py 按通道调曲线、加少量高光扩散与边缘衰减，再排片名。

## 多卡与恢复

对同一套源码，在每个空闲设备上分别设定 CUDA_VISIBLE_DEVICES，向同一个空的 WORK 目录运行以下命令。这个调用只做渲染。每个进程一次认领一帧。全部完成后，单独运行 score、grade、encode。

```bash
DEVICE=CUDA CUDA_VISIBLE_DEVICES=0 DISTRIBUTE=1 ./make.sh render
```

也可将每个场景拆为不同步长。下面取二校门场景的偶数帧。将最后三个数字改为 1 384 2 可取奇数帧。三个参数依次为起始帧、结束帧（不含）、步长。

```bash
OUT="$PWD/work/frames" "$BLENDER" -b --factory-startup -t 4 --python-exit-code 5 -P device.py -P shoot.py -- gate --frames 0 384 2
```

作业被中断时，先确认相关进程均已退出。检查不完整的 PNG，移出损坏帧及同名残留 .lock，再运行相同命令补帧。重做某一镜时记得同步移出 work/print 中对应的调色帧。若要在 Blender 中查看连续动画，打开 scenes 步骤生成的布景，在相机视图中播放本地时间轴。工程采用确定性建模种子，光追和编码结果会随驱动、处理器、降噪器和 FFmpeg 构建版本产生小幅差异。

下载后在仓库根目录执行 `sha256sum -c SHA256SUMS` 可核对发布文件。需要检查影片时使用 `python3 check.py Tsinghua-Impressions.mp4`，该检查会全片解码并核对画幅、帧数、时间、音轨和片尾。

用 `python3 stills.py work/print work/stills` 可按发布版帧号导出十张 JPEG 静帧。片名时序与调色以 [finish.py](finish.py) 为准，帧号从零开始。
