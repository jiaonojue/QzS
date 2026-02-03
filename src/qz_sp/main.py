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

if __name__ == '__main__':
    p_Skey,uin=Login()
    Invisible(uin,p_Skey)