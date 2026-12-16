# 脚边的清华园

骑过学堂路时，离眼睛最近的常常是一截刷白的树根、一丛修齐的绿篱和停在它们背后的单车。复原这一层时，先从路上确认能看穿哪些空隙，再蹲到路缘的高度检查枝条、草和土的接触。下图是制作期间从同一台摄影机拍的两次试片。左边用简单形体检查位置，右边换上了枝叶。

![学堂路东沿，树池、短篱与单车之间的空隙](understory-road.jpg)

## 沿路看了什么

| 区域和镜头 | 实景及取舍 |
|---|---|
| 二校门 `gate` | [深秋走拍 03:15–03:29](https://www.bilibili.com/video/BV1ecraYoEBj/?t=195)可见门南的银杏和硬铺地。[03:41–04:20](https://www.bilibili.com/video/BV1ecraYoEBj/?t=221)向北，左边是一教路口和低墙收头，右边坡地升起。主通道只撒少量碎叶，开口留空，草簇沿两侧高低不同的绿地铺设。 |
| 日晷和礼堂 `dial`、`hall` | [绕日晷 01:05–01:13](https://www.bilibili.com/video/BV1QD4215767/?t=65)中石台方整，草边褐色，深处偏枯黄。[秋日过草坪 04:47–05:20](https://www.bilibili.com/video/BV1ecraYoEBj/?t=287)能看出草坪仍绿。试片取两者之间的状态，近石台压低草梢，长边两侧树下留更多枯叶。 |
| 文图与路口 `turn`、`library`、`courtview` | [由北向南的骑行 00:27–00:33](https://www.bilibili.com/video/BV15p4y1j79k/?t=27)可看到绿篱终点和横向空地。[西坡与采光井](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University_3.JPG)、[停车区](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University_4.JPG)、[Enrico Cano 的台阶与南侧照片](https://www.archilovers.com/projects/238959/library-of-the-tsinghua-university.html)用来区分坡地、平台和横向草带。保留圆厅脚下的空隙。落叶主要聚在树池角和台阶侧边。 |
| 学堂路 `ride` | [《秋的乐章》01:26–01:38、01:44、02:00–02:12](https://www.bilibili.com/video/BV1bt411S7xX/?t=86)核对两边树下的缺口和路西支路。路西延续矮篱，在路口截断。路东树池之间只在有种植土的位置排短篱。车行道沿缝零星积叶，路中保持干净。 |
| 三教 `third`、`court` | [三段门前全景](https://vr.tsinghua.edu.cn/jsdl1/1163.jhtml)转看红砖花墙上方的细长枝叶，再向壁像和横翼转。[一段门前回望](https://vr.tsinghua.edu.cn/jsdl1/1162.jhtml)能看出下沉院与上沿的关系。花池中用细秆配披针形叶模拟外形，品种待考。植被避开座阶、砖地和入口。 |
| 六教 `bfront`、`six`、`return` | [2023 年西北角](https://commons.wikimedia.org/wiki/File:清華六教.jpg)核对石球、楼梯两侧和 C 区前的低灌木。[校方对永安寺古树的记录](https://www.tsinghua.edu.cn/info/1661/116299.htm)将两株银杏定位在古树林南端，那里加了扇叶。从 B 区梯顶回看仍留出人文楼入口，另用[2025 年人文楼南侧实拍 00:36–00:44](https://www.bilibili.com/video/BV1MxauzuE47/?t=36)复核门洞和植被的相对位置。 |
| 罗姆楼 `rohm` | [电子系图集](https://www.ee.tsinghua.edu.cn/info/1125/2602.htm)里的绿色和金色街角图拍摄时间相同，见[分区核对记录](rohm.md)。[2025 年 11 月 25 日照片](https://commons.wikimedia.org/wiki/File:THU_Rohm_Building_%2820251125153555%29.jpg)里，刻石边还有成片草地。试片选稍早的晚秋，扇叶沿两株银杏和外弧路缘聚集。 |

[清华大学 2019 年秋日组图](https://www.tsinghua.edu.cn/info/1183/38282.htm)和[2013 年组图](https://www.tsinghua.edu.cn/info/1183/39509.htm)用于对照树下暗部、向阳草色及地面疏密。修剪时间、清扫频率、树下杂草品种和逐日落叶量都缺少实测。参考照片和视频仅用于观察，以下图像均截自本工程的 Blender 试片。各次试片保留当时的建筑、路面和灯光。

## 返工记录

**修剪过的枝叶。** 第一版叶片像折纸。第二版在七片叶的透明度图中分别量了九道横截面，保留中脉偏移、卷边、叶尖和叶脉贴图。成对的叶子沿末梢转向，老枝向下逐级合并，篱下有空隙。下图是离地 62 厘米的试种区，左为初版，右为调整后。

![同一丛绿篱，左边为菱形叶片，右边为按轮廓重新生成的叶片](understory-pruning.jpg)

**学堂路树池。** 机位在三教西侧，离地约 78 厘米。从上往下依次为隐藏外部草、根和枯枝模型，加入压扁的原扫描，以及修复后的树池。第二次的树皮下有一道黑缝。原根系长在斜坡上，直接缩放会让坡面的边缘悬空。最后一次先用三次多项式拟合并扣掉原坡面，将扫描边界埋入土中，再让内圈避开白刷根部。干枝两端均检查土面。切换树池草束时保留了后续树木和单车的随机数序列。

![树池近拍，上为对照，中为悬空的扫描边缘，下为埋边并重排草丛后的树池](understory-roots.jpg)

**文图的坡。** 坡地有斜面、挡墙、圆形采光井和分段台阶。以实际建成的地形求交，整块草皮放不平时，拆成独立草簇分别落地，消除了原先阶边的矩形缺口。下图左为地表材质与树影，右为叠加草叶与坡顶灌木，机位为 `slope`。

![文图西坡同机位，采光井和台阶没有被草盖住](understory-slope.jpg)

**日晷后的长草坪。** 从上往下依次为只做近处、把近处草丛直接放大、单独做细叶的远景。第一张中间有明显横线，第二张远处枝叶过粗。第三张把较细的草叶一直铺到礼堂前，以距离控制株高。同一镜头沿整段轨迹计算细节等级，移动中保持不变。

![日晷右侧向礼堂看的草色和轮廓过渡，采用最下方](understory-lawn.jpg)

**罗姆楼刻石。** 上图铺得太匀。下图在迎风一侧留出草地，树下和路缘留有风积，碑刻中英文保持清楚。

![刻石下两次银杏落叶试铺](understory-autumn.jpg)

## 一阵风过去

细秆、灌木末梢和少量草叶与高树共用 `arbour.breeze` 的时空函数。草叶的位移随高度的平方增加，根部固定。大部分落叶静止。二校门和学堂路各两片，文图路口、登阶后各一片有翻起、落回和短滑。逐帧检查叶片旋转后的最低点与地面高度，阴影由同一几何体投出。轨迹为手工选点的近似运动，未模拟流体。静态落叶按中心点求地面高度，陡坡上叶尖可能略陷入草地。

![穿门时一片落叶被带起，左至右、上至下，每隔三帧](understory-gust.jpg)

在 1920 × 1080、24 帧每秒的摄影机上按原像素裁出两段，二校门第 77–109 帧共 33 帧，学堂路第 22–50 帧共 29 帧。上图抽取二校门第 83–104 帧，叶片侧立时很薄，翻转后靠近白线，影子与叶片短暂分离。骑行中绿篱和树池先后擦过镜头右边，近处横移和快门模糊最明显。两段用 0.38 帧快门，分别为 14 和 12 次采样。试片以 H.264、CRF 13 压缩后逐帧解码，与原始 PNG 核对了帧数，逐帧 RGB 峰值信噪比的中位数分别为 41.81 和 38.46 dB。数值只适用于这两段局部试片。

### 高分辨率局部复查

学堂路第 42–45 帧保持镜头、运动和 0.38 帧快门相同。取右下 1280 × 404 像素的同一片区域，分别用原尺寸和宽高各两倍的尺寸渲染，后者以 Lanczos 缩回原尺寸。下图第 43 帧局部从上到下为 1080p 每像素 12 次、4K 每像素 3 次和 4K 每像素 6 次采样。比较停放单车的车篮、停车标志与树下的绿篱边缘，第三组更清楚。第二组暗部仍有碎噪。

![掠过学堂路东沿，三次采样试验](understory-resolution.jpg)

这三组均用 OpenImageDenoise。去掉首次建场景的一帧，后三帧的局部渲染用时中位数依次约 4.64、10.53、11.64 秒。对停车带及树篱用稠密光流估算移动量，再将每对相邻帧配准，灰度绝对差的均值依次约 6.12、6.33、6.01，按 8 位灰度计。路过树干时会出现遮挡，差值也包含配准误差。样本仅有三对，不能据此推断全片的闪烁或时间开销。

### 运行开销

在 RTX 2080 Ti 上，用制作中的材质、树冠中等细节和快门模糊，按比例缩至 58%，各抽一帧、每像素 7 次采样。分别在新进程中关闭、开启地被，以约 0.38 秒间隔读进程内存高水位与显存，表列两次峰值之差。面数按地被生成器输出的独立网格计，未重复累加同一丛草的实例。另行合并的边缘土层未计入表中。实际开销随几何、视点、版本和采样配置变化。

| 试镜 | 地被面数 | 进程内存增量 MiB | 显存增量 MiB |
|---|---:|---:|---:|
| `ride` | 532,121 | 510 | 168 |
| `third` | 388,098 | 470 | 148 |
| `turn` | 560,106 | 563 | 168 |
| `library` | 610,761 | 647 | 180 |
| `dial` | 191,519 | 439 | 96 |
| `rohm` | 333,600 | 293 | 106 |

早期曾让大片草坪逐片变形，测试时占用过高。改为小部分近景草叶随风，复用其余网格。远处草层以固定轮廓和树影为主。

另将 13 个镜头在当时的整合版本中分别建场，检查顶点、索引、UV、颜色及镜头首尾与中间帧的物体变换，验证风动形态键没有移动地表以下的草根。学堂路的地被另做了一次独立打包试验。用新进程加载后，2,639 个物体共用 75 个网格，含土层在内所引用的 32 幅图均已内嵌可读。

## 原料、授权和复建

植被数据在 [assets/understory](../assets/understory/)，约 15.1 MiB。工程直接从本地读取网格数组及材质，不需要在线下载。下列 Poly Haven 和 ambientCG 原料均按 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 发布。对应许可说明见 [Poly Haven](https://polyhaven.com/license) 和 [ambientCG](https://docs.ambientcg.com/license/)。

| 原料与项目页 | 作者 | 使用范围 |
|---|---|---|
| [Grass Medium 01](https://polyhaven.com/a/grass_medium_01)、[Weed Plant 02](https://polyhaven.com/a/weed_plant_02) | Rob Tuytel 摄影，Rico Cilliers 建模 | 短草、叶丛和树池边的杂草 |
| [Grass Medium 02](https://polyhaven.com/a/grass_medium_02)、[Grass Bermuda 01](https://polyhaven.com/a/grass_bermuda_01) | Rico Cilliers | 疏叶、枯草和草梢，混用新旧叶色 |
| [Shrub 02](https://polyhaven.com/a/shrub_02)、[Shrub 04](https://polyhaven.com/a/shrub_04) | Rico Cilliers | 三教花池的疏枝和近景灌木，另用 04 的叶片轮廓与纹理生成修剪绿篱 |
| [Dry Branches Medium 01](https://polyhaven.com/a/dry_branches_medium_01) | Rico Cilliers | 倒伏枯枝扫描 |
| [Root Cluster 01](https://polyhaven.com/a/root_cluster_01) | Jenelle van Heerden、Rico Cilliers | 根系扫描，减面、消除原坡度并将边缘收进土里 |
| [Searsia Lucida](https://polyhaven.com/a/searsia_lucida) | James Ray Cock 建模，Jenelle van Heerden 摄影 | 借其疏枝轮廓表现文图远处灌木，实际树种未确定 |
| [LeafSet006](https://ambientcg.com/view?id=LeafSet006)、[LeafSet009](https://ambientcg.com/view?id=LeafSet009)、[LeafSet027](https://ambientcg.com/view?id=LeafSet027) | ambientCG | 1K 颜色、透明度及 OpenGL 法线。分叶剪取后贴在弯曲叶面上，调整秋色。009 和 027 的颜色图与 [art/twigs](../art/twigs/) 共用。银杏扇叶由代码生成。 |

Poly Haven 模型采用 1K 版本，原文件和使用的图像均按各资产文件清单的 MD5 核验。ambientCG 的九幅图与相应的 `1K-JPG` 包逐字节核对。修剪绿篱、草坪、竹状细枝和银杏扇叶的几何生成代码见 [understory.py](../understory.py)。在仓库根目录可渲染一张树下视角和一张草坡。

```sh
UNDERSTORY=1 TREES=full PCT=100 SPP=14 MOTION=1 blender -b --factory-startup -P v2/film.py -- ride .38
UNDERSTORY=1 TREES=full PCT=100 SPP=14 blender -b --factory-startup -P v2/film.py -- library --views slope
```

`UNDERSTORY=0` 可检查原始占位形体，`WIND=0` 可检查静止状态。如需单独复核网格转换，将上表九个 Poly Haven 资产的 `<资产编号>_1k.blend` 与 `shrub_04_alpha_1k.png` 放到同一目录，指定尚未创建的输出目录。普通出片可跳过这一步。

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 5 -P v2/understory_import.py -- source-models converted-arrays
```

[转换脚本](../understory_import.py)只提取局部顶点、三角形索引和每个面角的 UV。带分级的模型取第 2 级，Shrub 02 取第 1 级。根系保留约 5.5% 的面。用 Blender 5.2.6 LTS 复导后，九份 `.npz` 和一份 `.npy` 与工程内的数据逐字节相同。
