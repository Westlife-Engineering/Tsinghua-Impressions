# 学堂路，去上课

本段由 [ride.py](ride.py) 和 [qingju.py](qingju.py) 生成，使用共享的 [studio.py](studio.py) 和 [grove.py](grove.py)。单位为米，向东为 X 正方向，向北为 Y 正方向。起点在三教西南侧，局部帧号从 0 开始。以每秒 24 帧计算，本段共 300 帧。

| 局部帧号 | 取景与动作 |
| --- | --- |
| 0–179 | 沿学堂路向北，视点约高 1.60 米。树干与路缘加速掠过，视线随骑行逐渐向右转向三教。留出一段无遮挡的时间看九开间、雨篷、两列题字和台阶。 |
| 180–299 | 省略转弯过程，切入三教北侧向东的小路。先从挡土墙与常绿树下经过，到路口抬头，露出六教 B 区的高墙、顶部横梁、浅色窗墙和 C 区弧面。 |

## 创作提示与依据

给这一段的创作提示是骑车上课时抬头看一眼三教，再从树后辨出六教。镜头留在骑行者的视线高度。车把、手和骑车人物都在取景之外。路面伸缩缝、树池、落叶堆、三教前的共享单车和门前花墙依次经过，进而把近景速度和楼体的尺度联系起来。

- [清华大学公开的考场区域图](https://yz.tsinghua.edu.cn/__local/F/70/20/3D9B71E19510928A1DE22AF5150_957DC86E_105469.pdf) 的校园总图与图 3 用来核对学堂路、三教、六教及其间支路的关系。六教位于三教东侧，从主路贴近三教时无法同时看到六教的完整正面，故采用第二个机位。[学校的六教介绍](https://www.tsinghua.edu.cn/info/1360/1410.htm) 和 [清华校友总会的建筑介绍](https://www.tsinghua.org.cn/info/1952/16872.htm) 说明了三区的平面形状、层数、连廊和古松。
- [学霸人生分享记的学堂路骑行短片](https://www.bilibili.com/video/BV1L4421D7q1/) 在公开网页播放，查看约第 5 至 12 秒的街景。由此观察高树冠、直干行道树的间隔、横向路缝与斜落路面的树影。该视频记录上课高峰，片中选择了安静时段。没有使用原视频的影像或声音。
- 葉又嘉于 2023 年拍摄的 [三教南侧望向平台](https://commons.wikimedia.org/wiki/File:清華三教.jpg) 与 [从西北侧路口看六教 B、C 区](https://commons.wikimedia.org/wiki/File:清華六教.jpg) 是两处主要照片依据。前者用于核对砖花墙、平台、矮灯和题字，后者用于核对转角高墙、窗洞、银灰立面、弧形体量、石球、斑马线及停车位置。
- そらみみ（Soramimi）于 2015 年拍摄的三教 [两翼交接](https://commons.wikimedia.org/wiki/File:No.3_Teaching_Building_of_Tsinghua_University.JPG)、[西立面](https://commons.wikimedia.org/wiki/File:No.3_Teaching_Building_of_Tsinghua_University_2.JPG)、[北翼](https://commons.wikimedia.org/wiki/File:No.3_Teaching_Building_of_Tsinghua_University_3.JPG) 用来比较窗距、柱间红色板带、门廊进深和阶梯。另查阅六教 [主入口](https://commons.wikimedia.org/wiki/File:No.6_Teaching_Building_of_Tsinghua_University.JPG)、[入口仰视](https://commons.wikimedia.org/wiki/File:No.6_Teaching_Building_of_Tsinghua_University_2.JPG)、[南向支路](https://commons.wikimedia.org/wiki/File:View_of_No.6_Teaching_Building_of_Tsinghua_University.JPG)、[三教北侧望向六教](https://commons.wikimedia.org/wiki/File:View_of_No.6_Teaching_Building_of_Tsinghua_University_2.JPG)，区分主入口和 B 区侧入口。与 [清华大学教室导览](https://vr.tsinghua.edu.cn/jsdl1.jhtml) 公开列表中 2025 年的封面照交叉检查门廊与道路细节。
- 以上九幅 Wikimedia Commons 照片均标为 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。图文、地图及视频的其他权利归各自原作者或发布机构。它们只供观察与比对。项目不分发参考文件，画面中没有投射照片或粘贴实景贴图。

## 清华紫与青绿色单车

[清华大学 2025 年骑行活动](https://www.tsinghua.edu.cn/info/1660/118703.htm) 记录了早期的紫色美团款。本片选择后来的青桔车型，颜色和细节参照 [滴滴青桔官方微博的清华联名款侧视图](https://weibo.com/2/detail/5278498689122777) 及 [《清新时报》2026 年 4 月图文报道的第 04 节](https://www.thepaper.cn/newsDetail_forward_32928508)。官方侧视图是宣传图。报道中的三张现场照片分别展示运抵校园的车辆、两色交错的停车队列、车筐与车把的斜前方近景。

根据这些视角，在 Blender 内独立建模。低跨弯管连接中轴与车头，车架的紫白过渡用程序节点叠加点阵。车篮、握把、刹车线、轮缘、辐条、挡泥板、链罩、座垫、后锁及脚撑都有单独几何。保留两色整排与少量反向停车。看不清的车架小字、标识、编号和二维码省略。单车结构和涂装按中景可辨认的程度近似，未经厂商尺寸核验。未使用品牌提供的模型、贴图或海报文件。

## 试片与复现

通过八轮场景预览、每六帧一张的连续构图检查、单车独立侧面与斜前方测试修正构图。降低三教题字前的灌木，增加六教高墙顶部留白，用独立生成的白干杨树和路缘落叶改善前景。另试过三组东南晨光和三组西南午后光。晨光的路面长影很清楚，朝西的三教门廊和题字则落入阴影。定稿选择南偏西约 34°、高度约 34° 的阳光，以保留石材亮面、窗洞暗部和车影。

在源码目录执行以下命令可查看指定秒数的静帧，或在新的输出目录中生成整段帧序列。后者会将镜头位姿、焦距和垂直移轴写入动画，切点在本段第 180 帧。

```bash
OUT=./test-ride blender -b -t 4 -P shoot.py -- ride 0.4 4.3 5.5 6.9 10 12.46
OUT=./frames-ride blender -b -t 4 -P shoot.py -- ride --frames 0 300 1
```

这是为两个地面机位搭建的场景。尺寸由实景透视、层数和地图相对比例推估。不同年份的照片提供互补角度，树位、停放密度、窗扇开合和路缘细部有所取舍。模型只展开镜头能见的建筑面，远处以树冠和绿篱收尾，不能作为校园测绘成果或完整的自由漫游模型。
