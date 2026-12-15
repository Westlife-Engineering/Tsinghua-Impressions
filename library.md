# 文图 · 从树冠下降

### 取景依据

[清华大学的介绍](https://www.tsinghua.edu.cn/info/1360/81966.htm)说明了平面上的钥匙形轮廓和启用时间。[馆方介绍](https://lib.tsinghua.edu.cn/hs/gk/bgjj.htm)和[建筑资料索引](https://architecture-history.org/architects/architects/BOTTA/OBJ/2008-2011%2C%20Humanities%20and%20Social%20Sciences%20Library%20of%20the%20Tsinghua%20University%2C%20Beijing%2CPeople%E2%80%99s%20Republic%20China.html)用于确认建筑身份。以下资料全部用于观察，未将图纸或照片放进模型。

- [剖面与立面](https://architecture-history.org/architects/architects/BOTTA/PIC/HC001.JPG)中，底层柱廊退后，三层深窗向外倾。横翼另一侧地坪较低。比较[底层](https://architecture-history.org/architects/architects/BOTTA/PIC/HC002.JPG)、[中层一](https://architecture-history.org/architects/architects/BOTTA/PIC/HC003.JPG)、[中层二](https://architecture-history.org/architects/architects/BOTTA/PIC/HC004.JPG)和[顶层](https://architecture-history.org/architects/architects/BOTTA/PIC/HC005.JPG)，可以追踪圆形阅览区的外缘、柱列和背后矩形翼的咬合关系。没有将图纸中的全部细部视为竣工状态。
- [草坪侧全貌](https://architecture-history.org/architects/architects/BOTTA/PIC/HC01.JPG)、[圆厅与侧翼](https://architecture-history.org/architects/architects/BOTTA/PIC/HC02.JPG)、[窗洞内侧](https://architecture-history.org/architects/architects/BOTTA/PIC/HC03.JPG)、[端墙与地坪](https://architecture-history.org/architects/architects/BOTTA/PIC/HC04.JPG)、[另一长立面](https://architecture-history.org/architects/architects/BOTTA/PIC/HC05.JPG)区分了两侧窗带。另看了[中庭仰视](https://architecture-history.org/architects/architects/BOTTA/PIC/HC07.JPG)和[天窗](https://architecture-history.org/architects/architects/BOTTA/PIC/HC08.JPG)，这些内景只能印证中庭顶光，无法确定屋面的细部。
- [圆厅前窗列近照](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University_2.JPG)、[坡地侧](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University_3.JPG)、[端部停车区](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University_4.JPG)、[两体量接缝](https://commons.wikimedia.org/wiki/File:Library_for_social_science_in_Tsinghua_University.JPG)补充了不同年份的树冠、退台、嵌窗、石板分缝和玻璃上的紫色防撞带。照片授权及作者见各自原始文件页。

### 构图试验

[建模脚本](library.py)按整圈 72 份建立圆厅，横向石板坐标随方位角展开，窗洞有侧壁、窗台、深色金属横框和独立玻璃。首版将窗面贴在一个内圆上，上部洞口在侧看时过黑。第二版让玻璃随每一层的半径后移，放缓石材色差，拉开机位以免切掉檐口。最后增加草叶和远树，逐帧检查前景枝梢退出画框的过程。

圆厅直径约 42 米、总高约 19 米是为这个机位选择的近似尺度。镜头沿草坪侧移动约 25°，高度从约 17.6 米下降到约 6.4 米。这样能看到圆形外缘和两翼的进深，同时把缺少完整实拍依据的屋面、后场和远处街区留在画外。草坪、花床、树位根据多季节照片调整。模型集中在草坪侧，较低的背街、后侧地下层和内部阅览空间没有展开。
