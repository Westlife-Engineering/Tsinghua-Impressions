# 第一幕 · 从二校门望向大礼堂

[场景源码](gate.py)　|　24 帧每秒　|　0 至 383 帧　|　镜头内时间 0 至 16 秒

### 视线与剪辑

开场稍偏西，镜头向前走二十余米。让观众先读到门楣，随后让拱脚、砖垛和石柱从画面两边移走。门洞里先露出白色柱廊和一小段红砖，树梢间才看得见穹顶。摄影机在约第 7.4 秒越过门楼中心，停留片刻看林荫路尽头的草坪。

第 216 帧切到草坪南端，省去中段步行。在日晷西南侧起步，向右前方移过石座，视点略微升高，等日晷移出左侧，再把注意力留给大礼堂。两镜共用一个三维场景。第二镜焦距从 33 毫米逐渐收至 55 毫米。

[清华有关中轴线的文章](https://www.tsinghua.edu.cn/info/2116/81124.htm)和[2025 年校园图](https://beijingcitylab.org/tsinghuafinder/assets/campus-map.webp)解释了一个拍摄难点。门内道路和礼堂草坪的轴线错开了。模型中两条轴线平行，草坪轴线向东移 6.63 米，门楼至日晷和日晷至门廊分别取 83 米和 122 米。这些数值是按画面比例和遮挡关系选定的场景参数。校园示意图只用来判断东西关系、道路走向和邻楼位置。

### 实景依据

- [二校门正面雨景](https://commons.wikimedia.org/wiki/File:Former_gate_of_Tsinghua_University.JPG)、[斜角雨景](https://commons.wikimedia.org/wiki/File:Former_gate_of_Tsinghua_University_2.JPG)、[较早的晴天侧视](https://commons.wikimedia.org/wiki/File:Thu_gate.JPG)和[复建后门楼照片](https://commons.wikimedia.org/wiki/File:The_second_gate_of_Tsinghua_University_rebuilt_in_1991.jpg)用于比对主次三券的净宽、柱子在砖垛前的进深、门楣分块和侧翼卷草。区分了[图库](https://commons.wikimedia.org/wiki/Category:2nd_Gate,_Tsinghua_University)中的北京实景、异地仿建与模型。
- [清华校园景观](https://www.tsinghua.edu.cn/zjqh/xyfg/xyjg.htm)中的二校门低机位、大礼堂斜俯拍、科学馆、清华学堂和清华路照片，提供了壁柱背后的退台、交叉坡屋顶与八角鼓座的相接方式，以及远处两侧建筑的材质线索。[清华对二校门的介绍](https://www.tsinghua.edu.cn/info/1360/1397.htm)用于核对匾额题字与复建背景。
- [日晷向北的低机位](https://commons.wikimedia.org/wiki/File:1_Tsinghua.jpg)、[草坪全景](https://commons.wikimedia.org/wiki/File:12_Tsinghua.jpg)、[大礼堂斜视](https://commons.wikimedia.org/wiki/File:View_of_Grand_Auditorium_of_Tsinghua_University.jpg)和[礼堂正面](https://commons.wikimedia.org/wiki/File:Tsinghua_University_-_Grand_auditorium.JPG)用于校对晷面倾角、屋顶轮廓、三开间拱门、二层阳台、台阶和两根旗杆。建筑构造另参阅[大礼堂建筑述评](https://www.thepaper.cn/newsDetail_forward_28977532)。
- [清华大学校园生活摄影集](https://gmba.sem.tsinghua.edu.cn/images/Tsinghua_University_Campus_Life_Photo_Album.pdf)中林荫步道、屋顶侧面、夜色草坪和《雪中日晷》互为补充。雪景近照能看清石座正面椭圆章的布局。[清华校史馆关于日晷方位变化的注释](https://xsg.tsinghua.edu.cn/info/1005/1165.htm)与[校史词条](https://www.tsinghua.edu.cn/info/1182/108107.htm)帮助区分最初安放和后来的朝向。
- [2024 年校园漫步](https://www.bilibili.com/video/BV1Ds421c7KZ/?t=1548)从约 25 分 48 秒至 28 分钟的连续视角，核对了草坪边缘的花带、步道宽度、路灯、停放的自行车与两边建筑。另检查了[清华冬日视频](https://jingxuan.douyin.com/m/video/7454036639367597349)的二校门正面，冬天稀疏的树冠能更清楚地看到远处门廊。

### 造型与试片

三个券洞分别用拱上墙体、放射状券石、分层拱线和楔形拱心石构出。门楼保留青砖与偏暖白石的区别，柱头和线脚各自投影。按原匾从右到左的字序，为「清華園」重画了有粗细变化的笔画。日晷用倾斜圆盘、晷针、同心刻线、石质卷草和中心椭圆章构成。正面的「行勝於言」分两竖行逐笔造型。大礼堂单独搭出四根柱、三扇铜门、阳台、山花、鼓座菱形带与金属穹顶的接缝。

第一轮白模调过门额在镜头上缘停留的时间。带树试片中，门内树冠连得过密，日晷正面也落在暗部。之后分开树距和树高，移走挡住日晷受光的几株树，调整了门前斑驳树影的位置。对照正立面照片加高礼堂山花，降低穹顶弧度，并让斜屋面从两侧露出来。最后按近景照片重做日晷铭文、草叶密度过渡和石材风化，检查了 27 个时间点的连续构图。

可在工程目录内用 Blender 检查关键时刻。设备与采样设置遵循主工程说明。

```sh
blender -b -t 4 -P shoot.py -- gate 0 3.43 5.7 8.6 9 10.72 12.62 15.96
```

### 适用范围与素材

本幕采用实景比例的艺术化近似。保留门前石钵，省略不同年代照片中的活动护栏、锁链、中心花钵和人群，给镜头留出通路。邻楼只建到画面所见的体量、屋面、窗带和檐口，后侧、内部及远处设备没有测绘依据。日晷只复现朝向镜头的文字，背面与侧面铭文简化，细刻线不能用于实际计时。树木分布和秋色为本片重新设计。

以上资料只供观察与比对，图片、地图和视频版权归各自权利人。仓库不收录其影像、声音或贴图。本幕建筑、铭文笔画、花草造型与摄影机路径均由脚本生成，小字使用主工程同附的字体及其许可。
