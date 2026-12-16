# 清华印象 · Tsinghua Impressions

[![深秋的学堂路，三教在右，沿路向北去文图](v2/cover.jpg)](https://raw.githubusercontent.com/Westlife-Engineering/Tsinghua-Impressions/main/v2/Tsinghua-Impressions-II.mp4)

**[观看第二版](https://raw.githubusercontent.com/Westlife-Engineering/Tsinghua-Impressions/main/v2/Tsinghua-Impressions-II.mp4)**　·　53.67 秒　·　1080p　·　24 fps　·　立体声

[下载百处回望 · 离线导览](https://raw.githubusercontent.com/Westlife-Engineering/Tsinghua-Impressions/main/v2/Tsinghua-Walk.html)　/　[18 幅 4K 静帧](v2/stills/)　/　[两轮试片与返工对照](v2/research/review.md)　/　[重建场景与影片](v2/BUILD.md)

过二校门，先向左看一眼通往一教的路。等日晷上的四个字退到一旁，大礼堂才露出全貌。车铃响起的时候，沿学堂路往北，文图在前面，右手一排自行车后是三教。最后去电子系，看银杏树和街对面的楼在玻璃上掠过。

全片由 Blender 建模、Cycles 渲染。文图、学堂路、三教和六教共用一套坐标和高程。从门内看回街口、从院底看向楼上，这些角度都留在模型里。校歌采用器乐编配，配合风、脚步、轮胎和一声铃。

| 片中时间 | 路线 | 实景与建模笔记 |
|---|---|---|
| 00:00 | 二校门、日晷、大礼堂 | [门前门后与草坪四周](v2/research/heritage.md) |
| 00:12.50 | 文图西阶、人文楼与向北的学堂路 | [路口、停车区和高差](v2/research/library.md) |
| 00:27.63 | 三教北阶与下沉院、六教 B 区入口和平台 | [题字、连廊与回望](v2/research/academic.md) |
| 00:41.83 | 罗姆电子工程馆 | [刻石、双翼与玻璃圆筒](v2/research/rohm.md) |
| 00:49.67 | 中英文片尾 | [音乐与环境声](v2/research/sound.md) |

## 暂停，转身

[![六个机位，从门洞里的隔离墩到罗姆楼街角](v2/route.jpg)](v2/stills/)

导览是一个独立 HTML 文件，下载后用浏览器打开。用左右方向键换景，点图放大。进入「文图与教学区」，在第 17 和 18 处原地转向，再到第 30 和 31 处，从三教玻璃门前往学堂路看。第 44 至 46 处在六教 B 区门边，沿扶手能看到刚走过的台阶。

导览每一处都对应 Blender 文件中的相机和同号时间线标记。[构建说明](v2/BUILD.md)列出了生成三份可自由观察的 .blend、14 个电影镜头和 4K ProRes 4444 母版的命令。仓库提供压缩预览，另存的母版和大型打包场景可由代码重建。

建筑根据不同年份的照片、视频、全景、地图和公开图纸估建。未逐点实测。部分高差、入口内侧、路边设施和植物有推断，背景建筑和非入镜室内有简化。校内标识与停车情况会随时间变化。

[摄影与灯光试验](v2/research/production.md) · [地被与风](v2/research/understory.md) · [石材、红砖和玻璃](v2/research/surfaces.md) · [画面素材与许可](v2/ASSETS.md) · [声音采样与署名](CREDITS.md) · [发布文件校验](SHA256SUMS)

## 第一版

**[直接观看第一版](https://raw.githubusercontent.com/Westlife-Engineering/Tsinghua-Impressions/1766b6e54b26dd11da58c2527019ce9c0af683a1/Tsinghua-Impressions.mp4)**　·　44.5 秒　·　[固定提交 1766b6e](https://github.com/Westlife-Engineering/Tsinghua-Impressions/tree/1766b6e54b26dd11da58c2527019ce9c0af683a1)

第一版影片、源码和制作笔记保留在仓库根目录。新增的工程、导览和第二版影片位于 [v2](v2/)。
