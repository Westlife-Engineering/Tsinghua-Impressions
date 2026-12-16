# 学堂路和文图的交接

我从三个方向核对这片地。沿学堂路向南可以辨认一道斜向水边的开口、一条向东的小路和文图端墙。上了文图西侧台阶再转身，脚下的街道与身后的圆厅有一层左右的高差。人文楼建成后，从南面来的人要先看见这栋楼的门廊。

## 平面与断面

[学校 2025 年 12 月地图](https://www.tsinghua.edu.cn/zjqh/xyfg/xydt.htm)用来辨认地名和各楼的相邻关系。[清华考场图](https://yz.tsinghua.edu.cn/__local/F/70/20/3D9B71E19510928A1DE22AF5150_957DC86E_105469.pdf)图 3 可检查三教、六教与支路。[Esri World Imagery](https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export?bbox=116.314%2C39.996%2C116.335%2C40.010&bboxSR=4326&imageSR=3857&size=4000%2C3480&format=jpg&f=image)的冬季视野露出屋顶、路口和草地轮廓。[局部](https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export?bbox=116.3194%2C39.9998%2C116.3254%2C40.006&bboxSR=4326&imageSR=3857&size=2200%2C2968&format=jpg&f=image)还可区分人文楼西墙的偏角、圆厅天窗和新土木馆之间的庭院。没有将影像铺作地面。地图可更新，拍摄日期和楼顶相对地面偏移量不明。[2014 年的一份校内建筑位置记录](https://github.com/lizy14/Tsinghua-Coordinates)也可用于检查相对次序，文图是简化多边形且采集早于人文楼竣工，未用作轮廓。

在约 0.448 米每像素的全区视野上，取三教北支路与学堂路相交处作估算原点。X 向东，Y 向校园北，图上三教横翼向东约偏北 2.1°。学堂路中心取 x = 0.7 − 0.065 y，主车道等宽 11.2 米，按路缘、单车尺度、树间距试配。道路标高取零。模型中圆心约在 (56.6, 102.2)，北侧横翼到人文楼之间的区域包含入口、斜坡、平台、光井和两楼的前场。不是施工尺寸。

[清华的介绍](https://www.tsinghua.edu.cn/info/1360/81966.htm)与[馆方](https://lib.tsinghua.edu.cn/hs/gk/bgjj.htm)确认设计背景和约两万平方米总面积。对照 [剖面](https://architecture-history.org/architects/architects/BOTTA/PIC/HC001.JPG)、[首层](https://architecture-history.org/architects/architects/BOTTA/PIC/HC002.JPG)、[二层](https://architecture-history.org/architects/architects/BOTTA/PIC/HC003.JPG)、[三层](https://architecture-history.org/architects/architects/BOTTA/PIC/HC004.JPG)及[上层](https://architecture-history.org/architects/architects/BOTTA/PIC/HC005.JPG)，北翼与圆环相扣，侧翼底层后退，南面地坪抬高。柱列的节距约为 15°。竣工照和剖面中的尺寸比例不能完全重合。

## 关键机位

| 模型检查机位 | 查看过的实景 | 如何使用 |
|---|---|---|
| intersection、parking、fork | [清芬至文图再到六教](https://www.bilibili.com/video/BV15p4y1j79k/?t=28)，2023，00:14–00:36，每秒查一次，尤其 00:28–00:32 | 从北向南看两侧路缘、隔离绿篱和圆厅。向东转时看到方树池、白刷树脚、小树和两层通窗。停车位在横翼北侧的低地。 |
| long、south、opposite | [秋的乐章 04](https://www.bilibili.com/video/BV1bt411S7xX/?t=81)，2018，01:04–02:32，约每两秒查一次 | 01:26–01:38 核对坡地斜线和横向开口，01:41–01:58 为西侧实验室，02:00–02:12 看三教在主道上的退距。其时人文楼还在施工，未照搬围挡。 |
| north | [路名介绍](https://www.bilibili.com/video/BV1bz4y1h7Gq/?t=8) 00:08–00:24、[骑行](https://www.bilibili.com/video/BV1L4421D7q1/?t=6) 00:05–00:13、[上课高峰](https://www.bilibili.com/video/BV18e4y1n7J7/?t=8) 00:06–00:14 | 看水泥路面收缩缝、树列和灯杆。后两段竖片主要作为尺度线索。树种参考[校方记录](https://www.tsinghua.edu.cn/info/2965/104870.htm)，分支高度按季节估计。 |
| canosteps、upper | [Enrico Cano 摄影，Mario Botta Architetti 项目页](https://www.archilovers.com/projects/238959/library-of-the-tsinghua-university.html)的西北角大图、[同一端墙的另一个角度](https://architecture-history.org/architects/architects/BOTTA/PIC/HC04.JPG)、[北立面](https://architecture-history.org/architects/architects/BOTTA/PIC/HC05.JPG) | 三道休息平台分出四跑。按四组各八级、高差 4.22 米试建，实际踏步数未逐级测量。检查端墙窄槽、底部挑空、石板错缝、齐坡镶边。 |
| landing、gable | [入馆前的短摇镜](https://www.bilibili.com/video/BV1Ga4y1o7i9/?t=153)，2023，02:33–02:38 逐秒看、[两体量接缝](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University.JPG) | 入口处紫底白字、石墙侧牌、门前灰石、紫色防撞带和灰圆柱，台阶向南到达后向左看。 |
| lawn、slope | [南面全貌](https://architecture-history.org/architects/architects/BOTTA/PIC/HC01.JPG)、[东翼](https://architecture-history.org/architects/architects/BOTTA/PIC/HC02.JPG)、[东翼深槽](https://architecture-history.org/architects/architects/BOTTA/PIC/HC03.JPG)、[圆厅](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University_2.JPG)、[坡地](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University_3.JPG)、[停车区](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University_4.JPG) | 屋檐直径从第一版的约 42 米调到约 53 米。用南面照片窗中心投影、轮廓宽、底层柱间距试配，取整周 72 格的节距。能确认窗宽从下向上增加，层层回退的窗玻璃向内藏。不同季节的植被和停车密度各异。 |
| mmw、southwest | [基金会大图](https://www.tuef.tsinghua.edu.cn/info/1073/2679.htm)、[清华大学出土文献研究与保护中心的正西和南侧实拍](https://www.ctwx.tsinghua.edu.cn/zxgk/lxwm.htm)、[北京城市实验室](https://beijingcitylab.org/tsinghuafinder/place-humanities-foyer.html) | 门廊架空，西面七道深长窗。看人文楼的遮挡、圆厅下沿、斜向上台地边和路旁地面停车的距离。 |
| roof、northeast | 北京城市实验室的[屋顶](https://beijingcitylab.org/tsinghuafinder/place-humanities-roof.html)、[阅览区](https://beijingcitylab.org/tsinghuafinder/place-humanities-skylight.html)、[土木馆外斜撑](https://beijingcitylab.org/tsinghuafinder/place-civil-exterior-bracing.html)及[馆方内景](https://lib.tsinghua.edu.cn/hs/gk/gsfm.htm) | 圆顶中部有放射肋，外侧有两圈屋面绿化和环路，横翼是设备屋面。天窗直径、维护通道宽度和设备为估计。 |

以上均为观察资料，网站和作者保留原图、视频及图纸权利。Commons 四张照片作者为 Soramimi（そらみみ），原页标明各自许可。校内细小标志和其他年份的更改以现地为准。

## 从镜头边缘继续查

**00:12.50–15.67　街口向左。** 从北往南走，左边收进低于门厅的停车区，右边保留学堂路向南的树列。尾段摄影机靠近西北角，近处停着的车和台阶以下的玻璃一起交代高差。除上表外，另对照了 [2025 年 9 月发布的文图和人文楼相册影片](https://www.bilibili.com/video/BV1MxauzuE47/?t=18) 00:07–00:14 和 00:18–00:33。逐秒查看，重复的照片按同一方向处理。端墙竖向接缝、窗框折入暗部、树干下部刷白、小树和停车边界均据此改动。坡地与台阶接缝处早期有一块共面的黑斑，拆开平台与侧壁后在转弯和楼梯上方分别回查。

**00:15.67–20.17　沿墙上楼。** 左边是高端墙，视线越过墙尾才带出入口和右边的人文楼。放大[进门视频](https://www.bilibili.com/video/BV1Ga4y1o7i9/?t=154)的 02:34.4–02:36.8，每 0.1 秒查看一帧，共 25 帧。紫色「人文社科图书馆」横牌正下方有浅色实墙、并列的通知和一处深色竖边。右边玻璃前露出绿色垫子。第一次审片认为正前方像堵墙。补查后的处理是保留墙和公示栏，把旁边可开启的门、拉手、贴带、门垫、圆柱与室内光分开，收尾稍多向左转。一处墙面之后的门组延伸和垫子大小仍是估计。再看[反向照片](https://www.bilibili.com/video/BV1MxauzuE47/?t=118) 01:39–02:08，尤其 01:58。把低矮接缝改为退到圆柱后的高玻璃界面，移除先前突出过多的檐板。

**00:20.17–22.54　从人文楼看文图。** 实拍南向全貌里，圆筒下沿有一段会隐入坡顶，前场横向铺开。把相机移到人文楼廊下，让近侧柱、檐和从斜坡转成水平的地坪进入画面。另查[同一相册](https://www.bilibili.com/video/BV1MxauzuE47/?t=51) 00:49–01:01 的南廊铺装、栏杆和绿化。向东查看 01:03–01:20、[清华设计院项目介绍](https://www.thad.com.cn/front/page/news_info?id=231)、[土木系现场照](https://www.civil.tsinghua.edu.cn/ce/info/1112/2168.htm)、[冬季西面](https://commons.wikimedia.org/wiki/File:清華土木館冬景.jpg)和[新土木馆](https://commons.wikimedia.org/wiki/File:清華大學新土木館.jpg)。两座建筑之间留有院地与通行口。校正了铭牌与院墙穿插的位置。[早期景观方案](https://la1.thupdi.com/project/view?id=2569)只用于理解场地，近期实景优先。

**00:22.54–27.63　沿学堂路北行。** 这里另切到三教以南，沿路向文图骑行。三教、文图、四教、六教都在同一套米制坐标内。主道中心线在 Y 约 150 米和 240 米处改变方向。摄影机沿右半幅前进约 29 米，先把北面的路留在画内，再向右看三教。

| 沿途所见 | 对照和取舍 |
|---|---|
| 左侧四教和通往西边的小路 | [四教近景](https://commons.wikimedia.org/wiki/File:No.4_Teaching_Building_of_Tsinghua_University.JPG)、[另一侧](https://commons.wikimedia.org/wiki/File:View_of_No.4_Teaching_Building_of_Tsinghua_University_2.JPG)、[四教转角](https://commons.wikimedia.org/wiki/File:清華第四教學樓%28真維斯樓%29.jpg)和[五教](https://commons.wikimedia.org/wiki/File:第五教學樓.jpg)。配合[从三教向西的视角](https://vr.tsinghua.edu.cn/jsdl1/1162.jhtml)以及[南行实拍](https://www.bilibili.com/video/BV1bt411S7xX/?t=120) 02:00–02:22，校准四教山墙、底层开口、支路、停车边带和楼后距离。老照片中的招牌随年份有变。 |
| 右侧停车区、三教及梯前台地 | 路面收缝、裸露树池与车排的比例取自多次北行和南行实拍。紫、青绿两色单车成组错停，轮胎、辐条和篮筐建成几何。车数、朝向和停车密度随时段变化。[校内路名报道](https://qxcm.tsjc.tsinghua.edu.cn/pc/folder120/folder650/2023-08-14/N5fUFot4aowuVBSU.html)辅助核对路牌和挂旗，挂旗使用简化图案。 |
| 前路、两边支路和身后 | 用冬季屋顶图确定宿舍带、球场、体育馆和工程物理方向的体量与空隙，远楼的开窗和檐高作概括处理。南面结合[新清华学堂](https://beijingcitylab.org/tsinghuafinder/place-new-auditorium.html)与[北京日报照片](https://xinwen.bjd.com.cn/content/s60459d43e4b0063e4e72b6fa.html)留出南侧建筑。 |
| 从六教平台向西回看 | [相册 00:36–00:42](https://www.bilibili.com/video/BV1MxauzuE47/?t=36)能对上石球、斑马线、树、单车和人文楼橙色遮阳。机位比平台低，见[教学区记录](academic.md)。 |

### 转身核验

在导览的 teaching 第 17、18 帧，相机固定在 (7.61, −77.20, 1.67)，只改变朝向，四教和三教分处路两边。第 22、23 帧分别从路上望向台阶、在台阶上回望，第 30、31 帧在同一点看门和看路。第 41、42、44、46 帧可检查六教 B 区平台。

导览会向正片外看得更远。[西侧补景](../westwalk.py)沿航图增加文南楼、文西楼方向的远楼和弯曲河道，并检查了桥下视线。第 15 帧缩到 480 × 270，在画面第 193 行每隔四列发一条射线，原先经楼缝穿空的十二条有十条落到建筑，两条落到树干。这个测试只检查了这些视线。远处窗列、河岸、桥面及树位有估算，导览没有完整建模整座校园。
