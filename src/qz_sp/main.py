"""
1.隐身访问
2.抓取周期
3.图形化页面
4.刷浏览量
5.一键全爬，分别爬取（说说，动态，照片，日志，点赞好友信息）
6.数据分析（发贴日期汇总，点赞数汇总）
7.切换访客账号（虽然已经隐身了）
8.Flask 本地 web 服务
"""

from utils.login import Login
from utils.invisible import Invisible
from utils.cre_File import  basic_CreFile,cre_PersonJson
from utils.qz_feeds import  contSp,proSp


if __name__ == '__main__':
    othUin='2241929627'#这边之后改成input
    p_Skey,myUin=Login()
    Invisible(myUin,p_Skey)
    note=contSp(p_Skey, myUin, othUin)
    profile=proSp(p_Skey, myUin, othUin)
    fil_Path=basic_CreFile(myUin,profile['QQ名'],note)
    cre_PersonJson(profile,fil_Path['ProfileInfo'])