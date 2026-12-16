"""Collect the visit.py and plates.py outputs into one portable, offline HTML file."""
from pathlib import Path
import json,sys,math,base64,csv
import cv2 as cv
from printfilm import read,chemistry
DESCRIPTIONS={
'historic':[
    ('二校门','门前花钵 / 券下北望 / 回身看隔离墩 / 朝一教转弯 / 西侧岔口 / 树下布告栏 / 一教门厅 / 隔路看一教 / 树下向北'),
    ('草坪四周','草坪西南路口 / 清华学堂 / 二教方向 / 行胜于言 / 晷面与刻度 / 晷座背面 / 草坪边界 / 向南回望 / 科学馆方向'),
    ('大礼堂','上南阶 / 中轴北望 / 西侧山墙 / 纪念石 / 校训石 / 柱廊与山花 / 门扇 / 柱头与檐下 / 西侧过道 / 站在门口看草坪 / 东侧钟亭 / 总览模型边界')],
'teaching':[
    ('文图','学堂路岔口 / 北侧停车区 / 西北角台阶 / 贴近山墙 / 回望车棚 / 登上平台 / 向左看入口 / 坡地挡墙 / 西南望圆厅 / 南面退台 / 人文楼门廊'),
    ('学堂路','向南看树列 / 实验楼前 / 四教转角 / 四教西侧纵深 / 向北去文图 / 路上向西 / 同处向东 / 三教木格栅 / 向东看停车区 / 车棚外回望'),
    ('三教','北侧宽阶 / 阶上回看 / 平台上向右 / 跨院连廊 / 下沉院边 / 俯瞰西门 / 下沉庭院 / 红砖地面 / 西门入口 / 转身望学堂路 / 南侧题字 / 后巷 / 沿北支路向东'),
    ('六教','隔街看两翼 / B、C 区之间 / 连廊下入口 / 南侧树池 / 西南角桥下 / 石球旁看 B 区 / B 区楼梯 / 走到半程 / 侧看转折 / 门边回望 / 平台望街口 / 低头看台阶 / 东南角石刻 / 东侧入口 / 教学楼群俯视')],
'electronics':[
    ('罗姆楼外','沿南街向东 / 东南转角 / 银杏树下 / 刻石宽面 / 馆名 / 英文刻字 / 石后看街角 / 对面楼群 / 单车停放处'),
    ('门厅','正入口 / 柱间平台 / 进门 / 玻璃门内回看 / 檐下看街口 / 坡道与扶手 / 门边铭牌'),
    ('转到背面','沿东翼向北 / 西北望中庭 / 北侧步桥 / 内院弧面 / 西侧步桥')]}
REGIONS=['二校门至大礼堂','文图与教学区','罗姆电子工程馆']

def compile_album(data,dest):
    output=[]
    for ix,(region,groups) in enumerate(DESCRIPTIONS.items()):
        labels=[(chapter,t) for chapter,titles in groups for t in titles.split(' / ')]
        with (data/(region+'.tsv')).open(encoding='utf8') as f:
            rows=list(csv.DictReader(f,delimiter='\t'))
        assert len(rows)==len(labels)
        for j,(row,(chapter,name)) in enumerate(zip(rows,labels),1):
            assert int(row['frame'])==j
            image=read(data/region/('%02d.png'%j))
            a=chemistry(image,240+len(output),image.shape[1],grain=.34)
            ok,pic=cv.imencode('.jpg',cv.convertScaleAbs(a,alpha=1/257.),[cv.IMWRITE_JPEG_QUALITY,89])
            assert ok
            x,y,z,u,v,w,lens=[float(row[k]) for k in ('east','north','height','target_e','target_n','target_h','mm')]
            bearing=math.degrees(math.atan2(u-x,v-y))%360
            output.append(dict(area=REGIONS[ix],group=chapter,title=name,frame=j,set=region,view=row['view'],
                            x=x,y=y,z=z,angle=round(bearing,1),lens=lens,
                            jpeg=base64.b64encode(pic).decode()))
    page=Path(__file__).with_name('album.html').read_text(encoding='utf8')
    dest.parent.mkdir(exist_ok=True,parents=True)
    dest.write_text(page.replace('/*PLATES*/[]',json.dumps(output,ensure_ascii=False,separators=(',',':'))),encoding='utf8')
    print(len(output),'plates in',dest)
if __name__=='__main__':
    compile_album(*(Path(p) for p in sys.argv[1:]))
