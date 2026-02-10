"""
1.隐身访问
2.抓取周期
3.图形化页面
4.刷浏览量
5.一键全爬，分别爬取（说说，动态，照片，日志，点赞好友信息）
6.数据分析（发贴日期汇总，点赞数汇总）
7.切换访客账号（虽然已经隐身了）
8.Flask 本地 web 服务
#qq有种登录方式只要手机确认，叫快速登录你去抓包试试呢，host是ssl.ptlogin2.qq.com
#是否选择上次账号（uin）登录，（这一句话到时候打印出来，现在先不写默认在扫码前尝试，以后择时登录分支）如果选择记忆登录会用此文件数据尝试登录，登不上再提示扫码

"""

from utils.login import Login,memory_Login
from utils.invisible import Invisible
from utils.cre_File import  basic_CreFile,cre_PersonJson,cre_PU
from utils.qz_feeds import  contSp,proSp

if __name__ == '__main__':
    a=0
    if a==0:
        othUin='237572873'#这边之后改成input
        p_Skey,myUin=memory_Login()
        if not Invisible(myUin,p_Skey):
            p_Skey, myUin = Login()
            Invisible(myUin, p_Skey)
        note=contSp(p_Skey, myUin, othUin)
        profile=proSp(p_Skey, myUin, othUin)
        fil_Path=basic_CreFile(othUin,profile['QQ名'],note)
        cre_PersonJson(profile,fil_Path['ProfileInfo'])
        #检测不一样的时候，那个爬取时间不用比较
        #新的资料空一行 #不对，你改过一次后，每次爬都会和本地那文件不一样，直接读取行数，每次都从第一行开始写入新数据
    else:
        Invisible('3213152','gjhgj_hj_')
