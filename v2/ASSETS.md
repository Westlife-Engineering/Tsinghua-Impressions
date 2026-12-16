# 《清华印象》第二版画面素材

[逐文件清单](assets/credits.tsv)按仓库根目录的相对路径列出 79 个文件，涵盖 36 项外部素材。每行列出素材原名、作者、原始许可、来源链接、文件改动和随附文件的 SHA-256。两棵树的内嵌贴图随各自的 Blender 文件计入。建场和出片可直接读取本地素材。

[Poly Haven](https://polyhaven.com/license) 与 [ambientCG](https://docs.ambientcg.com/license/) 的模型、贴图和环境光照图均按 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) 发布。字体采用 SIL OFL 1.1。工程原创部分和校歌、乐器采样的说明见[制作与素材说明](../CREDITS.md)及[第二版配乐](research/sound.md)。

## 天空、地面与建筑

- [Autumn Field](https://polyhaven.com/a/autumn_field_puresky) 与 [Kloofendal 38d Partly Cloudy](https://polyhaven.com/a/kloofendal_38d_partly_cloudy_puresky) 分别由 Sergej Majboroda 和 Greg Zaal 拍摄，Jarod Guest 制作 Pure Sky 版。[布光脚本](daylight.py)在 `november` 模式中对齐两幅 2K HDRI 的太阳位置，混合天空，由单独的太阳光源投下阴影。
- [地面](surfaces.py)和[树皮](blades.py)用到 11 组材质。[art](art/) 顶层的 22 张 JPG 保持下载时的像素尺寸，用 FFmpeg 7.0.2 以 `-q:v 3 -pix_fmt yuvj444p` 重新编码。漫反射图用于取色和提取纹理，法线图按材质选用。路面裂纹、树干刷白和草地枯黄的分布由脚本调节。
- Amal Kumar 的 [Granite Tile 04](https://polyhaven.com/a/granite_tile_04) 和 [Red Plaster Weathered](https://polyhaven.com/a/red_plaster_weathered) 经[取样与通道合并](art/patina/pack.py)制成 `feldspar.png` 和 `render.png`。日晷上的 `fissure.png` 由[手绘折线和程序](art/patina/fissure.py)生成。处理细节见[建筑表面](research/surfaces.md)。

| 地面与树皮材质 | 作者 |
|---|---|
| [Asphalt 02](https://polyhaven.com/a/asphalt_02) · [Concrete Floor 02](https://polyhaven.com/a/concrete_floor_02) | Rob Tuytel |
| [Brushed Concrete](https://polyhaven.com/a/brushed_concrete) | Dimitrios Savva 摄影，Dario Barresi 处理 |
| [Gravel Concrete 02](https://polyhaven.com/a/gravel_concrete_02) | Charlotte Baglioni 摄影，Dario Barresi 处理 |
| [Cracked Concrete 02](https://polyhaven.com/a/cracked_concrete_02) · [Grass Ground](https://polyhaven.com/a/grass_ground) · [Withered Grass](https://polyhaven.com/a/withered_grass) | Charlotte Baglioni |
| [Bark Willow 02](https://polyhaven.com/a/bark_willow_02) · [Chinese Hackberry Bark](https://polyhaven.com/a/chinese_hackberry_bark) · [Jolcham Oak Bark 01](https://polyhaven.com/a/jolcham_oak_bark_01) | Charlotte Baglioni |
| [Pine Bark](https://polyhaven.com/a/pine_bark) | Dimitrios Savva |

## 树冠与地被

[树木库](art/twigs/)从 Rico Cilliers 制作的 [Tree Small 02](https://polyhaven.com/a/tree_small_02) 和他与摄影师 Rob Tuytel 合作的 [Pine Sapling Medium](https://polyhaven.com/a/pine_sapling_medium) 各选一株，保留 `tree_small_02_LOD1` 和 `pine_sapling_medium_b_LOD1`。两份库分别内嵌 10 张和 9 张贴图。[植树脚本](canopy.py)按树高缩放实例并加入风动。两人合作的 [Pine Tree 01](https://polyhaven.com/a/pine_tree_01) 只取松枝颜色和透明度，映射到程序生成的枝梢。

[Lennart Demes 的 ambientCG](https://docs.ambientcg.com/legal/) 提供六套 1K 叶片。树冠取 [009](https://ambientcg.com/a/LeafSet009)、[013](https://ambientcg.com/a/LeafSet013)、[014](https://ambientcg.com/a/LeafSet014)、[024](https://ambientcg.com/a/LeafSet024)、[027](https://ambientcg.com/a/LeafSet027) 的颜色图，按单叶取样并调色。地面落叶共用 009 和 027，另取 [006](https://ambientcg.com/a/LeafSet006)，三套均使用透明度和法线。银杏扇叶由程序生成。

[地被目录](assets/understory/)还包括九组 Poly Haven 模型的配套贴图和[转换脚本](understory_import.py)提取的网格、UV 与叶片轮廓。各组作者、选用部位、根系减面和复建方法见[地被记录](research/understory.md#原料授权和复建)。

## 字体

三款字体只改本地文件名。随字体一同分发的版权声明和 [SIL Open Font License 1.1](https://openfontlicense.org/open-font-license-official-text/) 原文见表中链接。

| 文件 | 字体与署名 | 用途 | 随附许可 |
|---|---|---|---|
| `v2/art/Hei.otf` | Adobe 的 [Source Han Sans CN Medium 2.005](https://github.com/adobe-fonts/source-han-sans/tree/2.005R/SubsetOTF/CN) | 楼名与标牌 | [Hei-LICENSE.txt](art/Hei-LICENSE.txt) |
| `fonts/Ma.ttf` | Ma Shan Zheng Project Authors 的 [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) | 中文片名与部分题字 | [Ma.txt](../fonts/Ma.txt) |
| `fonts/CG.ttf` | Cormorant Project Authors 的 [Cormorant Garamond](https://github.com/google/fonts/tree/main/ofl/cormorantgaramond) | 英文片名与场景文字 | [CG.txt](../fonts/CG.txt) |

[考证记录](research/)链接的校园照片、视频和建筑图纸用于核对尺度与外观，原件未随工程分发，权利归各原作者。仓库中的方位图为工程示意图，地被和材质对照图来自本工程试片。
