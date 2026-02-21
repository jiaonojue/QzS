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
#有必要，不然切换主账号之后会出错
9.多线程
#二维码超时失效自动重新获取
#备注和id适配包含emoji或者特殊符号的名字
#单纯的相册也不要忘记爬
#login不一直发包会登录请求失败？可尝试用matplotlib.use('TkAgg')观察
"""

from utils import Login,memory_Login,Invisible,basic_CreFile,cre_PersonJson,contSp,proSp,avatarSP,cre_Avatar,pinnedcommentSp


if __name__ == '__main__':
    a=1#调试参数
    if a==0:
        othUin='2241929627'#这边之后改成input  备用：2241929627
        p_Skey,myUin=memory_Login()
        if not Invisible(myUin,p_Skey):
            p_Skey, myUin = Login()
            Invisible(myUin, p_Skey)
        note=contSp(p_Skey, myUin, othUin)
        profile=proSp(p_Skey, myUin, othUin)
        fil_Path=basic_CreFile(othUin,profile['QQ名'],note)
        cre_PersonJson(profile,fil_Path['ProfileInfo'])
        cre_Avatar(avatarSP(othUin), fil_Path['ProfileInfo'])
    else:
        P_skey='o2wYX8-zl00z5qD1D4iOJDjcB4ZwheZd8U5qILY6W1s_'
        myUin='2174283523'
        othUin='2241929627'
        data_Key='9b21a185e673c566ff8e0a00'
        pinnedcommentSp(P_skey, myUin, othUin,data_Key)


#把第一个包的数据处理好，只用最基本的md语法来写
#有这个能力为什么要退而求其次，直接把所有数据分门别类有序保存起来，然后合并成md，md是给自己看的，改成web调用之前的分类而不是md
#建议什么浏览数，点赞数，所有时间，时间1时间2，所有发言评论都单独创建好各自的文件，最后再组合起来
#先别管什么md文件了，把内容爬下来了再整合上去，为了避免重复读取文件，中的的变量要留下来

#添加一个默认的好看的emoji，作为容错，万一有emoji本地没有就用这个替代
#图片和头像要重复保存，emoji不要  ##其实都搞shortcut快捷方式即可，但是要用相对目录,当然这个真目录在album里
#帖子内容和帖子时间在一个txt文件，中间可能有emoji要调用，直接填地址即可
#帖子图片视频分别保存在这个文件夹和album文件
#浏览数，部分点赞好友或者所有点赞好友对应id放到一个json文件
#评论区单独一个文件夹
#文件夹内存储头像图片，这个除了这边还会存储到allCommen/avatar
#文件夹内还有一个评论json，格式如下：name(id):ans(这个ans带着：和回复：和具体内容，都叫回复)
#文件夹内还有emoji,图片视频，这些除了在这里话要在allcommen/pic存储
#还有json，单独存储评论的name和ID