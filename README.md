# 清华印象 · Tsinghua Impressions

[![秋日二校门，门洞中可见大礼堂](stills/0009-gate.jpg)](https://github.com/Westlife-Engineering/Tsinghua-Impressions/raw/refs/heads/main/Tsinghua-Impressions.mp4)

**[观看或下载 MP4](https://github.com/Westlife-Engineering/Tsinghua-Impressions/raw/refs/heads/main/Tsinghua-Impressions.mp4)**　·　44.5 秒　·　1920 × 1080　·　24 fps　·　立体声

深秋午后，穿过二校门，沿日晷的石座看向大礼堂。镜头掠过文图的弧形窗列。车铃一响，转回学堂路，穿过树影、三教门前的单车和通往六教的路口。最后，天光映入罗姆电子工程馆的玻璃圆筒。

## 途中

| [日晷与大礼堂](gate.md) | [文科图书馆](library.md) |
|---|---|
| [![日晷](stills/0233-sundial.jpg)](stills/0233-sundial.jpg) | [![文图](stills/0433-library.jpg)](stills/0433-library.jpg) |
| **[学堂路](ride.md)** | **[三教与青桔单车](qingju.py)** |
| [![学堂路](stills/0548-xuetang.jpg)](stills/0548-xuetang.jpg) | [![第三教学楼前](stills/0654-third.jpg)](stills/0654-third.jpg) |
| **[六教](ride.md)** | **[罗姆电子工程馆](rohm.md)** |
| [![六教](stills/0778-sixth.jpg)](stills/0778-sixth.jpg) | [![罗姆馆](stills/0941-rohm.jpg)](stills/0941-rohm.jpg) |

[十张全尺寸静帧](stills) · [镜头表、创作提示词与制作记录](NOTES.md) · [音乐、字体、实景参考及许可](CREDITS.md)

## 工程

全部场景由 Blender Python 在空场景中搭建，用 Cycles 逐帧渲染。四个布景可由源码重新生成，包含六段摄影机运动。执行 `./make.sh scenes` 可生成带关键帧的可编辑 .blend 文件。执行 `./make.sh all` 可重建影片。环境配置、试帧、分卡与校验步骤见[构建说明](BUILD.md)。

[几何、材质与光照](studio.py) · [树木与自行车](grove.py) · [摄影与渲染](shoot.py) · [校歌改编及拟音](score.py) · [调色与片尾](finish.py)

作品根据不同季节的实景影像和公开图纸重建，建筑比例与街景细节为镜头所作的估算。音乐采用张丽珍作曲的《清华学校校歌》旋律，钢琴采样来自 Alexander Holm 的 Salamander Grand Piano，采用 [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)，长笛与弦乐采样来自 VSCO 2 CE，采用 CC0。
