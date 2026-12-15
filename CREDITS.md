# 制作与素材说明

《清华印象》是一部独立的校园建筑短片。原创部分包括 Blender 建模与摄影脚本、程序化材质和植被、剪辑、环境拟音、器乐编配及片尾。仓库提供工程供复现和查看。未为原创部分另行指定开源或素材再发行许可。其他作品及商标的权利由其权利人保留。

## 音乐和环境声

- 主题取自《清华学校校歌》，张丽珍作曲，汪鸾翔作词。旋律依据[清华大学章程附件四，第 16 页](https://www.tsinghua.edu.cn/__local/7/C1/9D/EDEBE103A9F77575927C44D5BD7_7BBDBA09_AD58A.pdf#page=16)，作者信息参照[清华大学校史馆考证](https://xsg.tsinghua.edu.cn/info/1003/3524.htm)和[校歌沿革](https://xsg.tsinghua.edu.cn/info/1005/1145.htm)。采用 1924 年发表的旋律，保留降 E 大调与四拍，取第 1 至 16 小节及最后四小节。片中没有演唱，也没有使用现成校歌录音。编配、和声、节拍变化、录音空间和尾奏写在 [score.py](score.py) 中。原曲不在下列乐器采样许可的范围内。
- 钢琴音色来自 Alexander Holm 的 [Salamander Grand Piano V3](https://archive.org/details/SalamanderGrandPianoV3)，取用 [Tone.js 分发的单音 MP3](https://tonejs.github.io/audio/salamander/C4.mp3)。[音源说明](https://sfzinstruments.github.io/pianos/salamander/)列明适用 [Creative Commons Attribution 3.0](https://creativecommons.org/licenses/by/3.0/)。本项目将 17 个单音解码、转单声道、重采样、截短并淡出，实际演奏时再移调、滤波、安排力度和声像、加入混响。
- 长笛、小提琴组与大提琴组取自 [Versilian Studios Chamber Orchestra 2 Community Edition](https://versilian-studios.com/vsco-community/)。录音 Sam Gossner、Simon Dalzell，切片 Elan Hickler / Soundemote。[源库版本](https://github.com/sgossner/VSCO-2-CE/tree/440300901dfe9275fd84e0b7763af1f8443ae62e)采用 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。本项目将 22 个单音转为 48 kHz 16 位单声道 WAV，校对实际音高，裁掉部分前后留白并淡出。
- [samples/sources.tsv](samples/sources.tsv) 逐项列出随附 WAV 与原始音频 URL。文件名中的数字是 MIDI 音高。降 E 大调的中央主音为 63。风叶、脚步、地面接缝、轮胎滚动、飞轮棘爪和车铃由程序合成，未截取参考视频音频。

## 字体与画面

- [Ma Shan Zheng](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 由 Ma Shan Zheng Project Authors 制作，用于中文片名和部分环境字。[SIL OFL 1.1 原文及版权声明](fonts/Ma.txt)。
- [Cormorant Garamond](https://github.com/google/fonts/tree/main/ofl/cormorantgaramond) 由 Cormorant Project Authors 制作，片尾使用可变字重 500。[SIL OFL 1.1 原文及版权声明](fonts/CG.txt)。两份字体只调整了本地文件名。
- [二校门与大礼堂](gate.md)、[文科图书馆](library.md)、[三教与六教](ride.md)、[罗姆电子工程馆](rohm.md)分列实景、图纸、视频与位置资料。它们用于观察和判断空间关系，版权归原作者。没有在成片中嵌入参考照片、视频画面或第三方建筑模型。建筑尺寸、植物与时间光线是场景估算。
- [清华校园景观](https://www.tsinghua.edu.cn/zjqh/xyfg/xyjg.htm)和[捕捉秋日](https://www.tsinghua.edu.cn/info/1183/99562.htm)用于核对常绿树与黄叶的比例、阳光照到草地和红砖时的颜色。[校园漫步](https://www.bilibili.com/video/BV1Ds421c7KZ/)用来判断步行尺度、日晷和礼堂的遮挡。[冬日清华](https://jingxuan.douyin.com/m/video/7454036639367597349)开头和末段给出了二校门正面的树列和门前尺度，约 21 秒处可见高峰期学堂路。[甲所与工字厅之间的秋林](https://www.douyin.com/video/7701498011775537654)用于观察草坪侧逆光和窄步道的斑驳阴影，没有把那里的道路线形搬到学堂路。
