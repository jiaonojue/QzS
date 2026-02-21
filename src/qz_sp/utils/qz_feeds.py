import os.path
import requests
import html
from src.qz_sp.config import nor_Referer,user_Agent,constellation_map,zodiacs,blood_type_map,marriage_status_map
import json
from datetime import datetime
from lxml import etree
import requests
import re
import json

from src.qz_sp.utils import Login


def calculate_g_tk(P_skey: str) -> int:
    hash_num = 5381
    for char in P_skey:
        char_code = ord(char)
        hash_num += (hash_num << 5) + char_code
    g_tk = hash_num & 0x7fffffff
    return g_tk

def avatarSP(othUin):
    url='https://qlogo4.store.qq.com/qzone/'+othUin+'/'+othUin+'/100'
    cookie={}
    headers={
        'referer':nor_Referer,
        'user-agent':user_Agent,
    }
    imgReq=requests.get(url,cookies=cookie,headers=headers)
    return imgReq.content


def proSp(P_skey,myUin,othUin):
    header={
        'User-Agent': user_Agent,
        'Referer': nor_Referer,
    }
    cookie={
        'p_skey':P_skey,
        'uin':'o'+myUin
    }
    url='https://h5.qzone.qq.com/proxy/domain/base.qzone.qq.com/cgi-bin/user/cgi_userinfo_get_all?uin='+othUin+'&g_tk='+str(calculate_g_tk(P_skey))
    profilInfo=requests.get(url,headers=header,cookies=cookie)#请求
    # fir_Feeds.encoding = 'utf-8'
    strProfileIndoJson=profilInfo.text[11:-3:]#把多余字符去掉改成纯json格式的str
    profileData=json.loads(strProfileIndoJson)#把json格式的str转换成了dict
    #profile是构建的新的dict，到时候直接以json形式保存到person.json
    profile={
        'QQ名':profileData['nickname'],
        '性别':'男' if profileData['sex']==1 else '女' if profileData.get('sex') == 0 else '未知',
        '年龄':str(profileData['age']) if profileData['age'] !=0 else '保密',
        '生日年份':str(profileData['birthyear']) if profileData['birthyear'] !=0 else '保密',
        '生日':profileData['birthday'],
        '生肖':zodiacs[(profileData['birthyear'])%12] if profileData['age'] else '',
        '星座':constellation_map[profileData['constellation']+1],
        '现居国家':profileData['country'],
        '现居省份':profileData['province'],
        '现居城市':profileData['city'],
        '家乡国家':profileData['hco'],
        '家乡省份':profileData['hp'],
        '家乡城市':profileData['hc'],
        '血型':blood_type_map[int(profileData['bloodtype'])] if profileData['bloodtype'] else '',
        '更新时间':(datetime.fromtimestamp(profileData['ptimestamp'])).strftime("%Y-%m-%d %H-%M-%S") if profileData['ptimestamp'] else '',
        'ID':str(profileData['uin']),
        '婚姻状况':marriage_status_map[int(profileData['marriage'])] if profileData['marriage'] else '',
        '空间签名':profileData['desc'],
        '个性签名':profileData['signature'],
        '职业':profileData['career'],
        '公司':profileData['company'],
        '邮箱名称':profileData['mailname'],
        '邮箱手机':profileData['mailcellphone'],
        '邮箱地址':profileData['mailaddr'],
        '工作经历':profileData['qzworkexp'],
        '学习经历':profileData['qzeduexp'],
    }
    print('已成功获取 最新个人信息')
    return profile


def contSp(P_skey, myUin, othUin):  # 返回的第一个是备注名，接下去全是content
    header = {
        'User-Agent': user_Agent,
        'Referer': nor_Referer,
    }
    cookie = {
        'p_skey': P_skey,
        'uin': 'o' + myUin

    }
    url = 'https://user.qzone.qq.com/proxy/domain/ic2.qzone.qq.com/cgi-bin/feeds/feeds_html_module?i_uin=' + othUin + '&i_login_uin=' + myUin
    fir_Feeds = requests.get(url, headers=header, cookies=cookie)
    fir_Feeds.encoding = 'utf-8'  # 避免中文乱码
    feed_Html = etree.HTML(fir_Feeds.text)
    fct_TimeTag=feed_Html.xpath('//*[@id="host_home_feeds"]/li/@id')
    note=feed_Html.xpath(f'//*[@id="{fct_TimeTag[0]}"]/div[1]/div[4]/div[1]/a/text()')[0]
    thread=[i.replace("fct", "") for i in fct_TimeTag if i]
    for n in thread:
        # con=''.join(feed_Html.xpath(f'//*[@id="feed{n}"]/div[1]/text()')).replace('\u200b', '<br>')#提取的是fct_2211,con要的是feed_2241
        con=feed_Html.xpath(f'//*[@id="feed{n}"]/div[1]/text()')
        print(con,'\n')

    print('已成功获取 动态内容')
    return note#帖子内容和帖子时间在一个txt文件，中间可能有emoji要调用，直接填地址即可

#黄钻的置顶动态多条评论会有展开选项，加载有点慢，遇见置顶动态要调用另一个单独的函数（置顶动态判断放cont开头，有置顶直接爬），第一个动态是置顶在这有显示class="f-single-top"
#不用每次都判断，第一个包判断一下就好了,最后这个contsp要全部整合成一个新函数供main调用
def pinnedfeedSp(P_skey, myUin, othUin):#服务器请求慢，且可能因网络问题而请求不到，需要TRY和报错 #网络不好多重试几次即可，设置超时次数为5，
#topicId时间戳可以不要，但还是留着吧
    pass

def pinnedcommentReq(P_skey, myUin, othUin,data_Key):

    header = {
        'User-Agent': user_Agent,
        'Referer': nor_Referer,
    }
    cookie = {
        'p_skey': P_skey,
        'uin': 'o' + myUin
    }
    url='https://h5.qzone.qq.com/proxy/domain/taotao.qzone.qq.com/cgi-bin/emotion_cgi_ic_getcomments?g_tk='+str(calculate_g_tk(P_skey))
    data='topicId=_'+data_Key+'&hostUin='+othUin+'&format=fs&qzreferrer=https://qq.com'
    pinComReq=requests.post(url, headers=header, cookies=cookie, data=data)
    pinComJson=re.search(r'(?<=frameElement\.callback\()(.*)\);',pinComReq.text).group()[0:-2]#去除str最后两个字符
    pinComDict=json.loads(pinComJson)
    return pinComDict


def pinnedcommentSp(p_Skey, myUin, othUin, data_Key):
    pinComDict = pinnedcommentReq(p_Skey, myUin, othUin, data_Key)
    t=1
    if pinComDict['code'] == -3000:
        print('若需获取置顶动态，请先登录')
        p_Skey, myUin = Login()
        pinComDict = pinnedcommentReq(p_Skey, myUin, othUin, data_Key)

    # 失败重试：{'code': 0, 'data': {'feeds': ''}, 'message': '', 'needVerify': 0, 'subcode': 0}
    # while ((not pinComDict['data']['feeds']) or (pinComDict['data']['feeds'] == '')) and pinComDict['code'] != 0 and t<8:

    while (not pinComDict['data']['feeds']) or (pinComDict['data']['feeds'] == ''):
        print(f'因网络问题需尝试重新获取置顶动态,正在进行第{t}次尝试')
        pinComDict = pinnedcommentReq(p_Skey, myUin, othUin, data_Key)
        t+=1
    print('成功获取置顶动态')
    pinComHtml=etree.HTML(pinComDict['data']['feeds'])
    nameList=pinComHtml.xpath('//*[@class="comments-item bor3"]/@data-nick')
    nameListWithImg=pinComHtml.xpath('//*[@class="comments-item bor3"]/div/div/div[contains(@class,"comments-content")]/a[.//img]')
    idList=pinComHtml.xpath('//*[@class="comments-item bor3"]/@data-uin')
    for i in range(len(nameList)):#到时候用items方法获取元组作为新字典key,val为list(time,content)
        #头像保存时命名就是他们id，这样方便调用，所以要新写一个createavatar
        commentorDict=dict()
        commentorDict[idList[i]]=nameList[i]
        print(commentorDict)

    for i in range(len(nameListWithImg)):
        commentorB=etree.tostring(nameListWithImg[i], pretty_print=True).decode('utf-8')
        #id=re.search(r'(?<="nameCard_)[^"]+',commentorB).group()#从class=content中再次获取id
        commentorHtml=html.unescape(commentorB)
        commentorNameEmojiUrlList=re.findall(r'(?<=src=")[^"]+',commentorHtml)
        # print(id)
        # print(commentorNameEmojiUrl)
        # print('\n')
        header = {
            'User-Agent': user_Agent,
            'Referer': nor_Referer,
        }
        for commentorNameEmojiUrl in commentorNameEmojiUrlList:
            commentornameEmojiReq=requests.get(commentorNameEmojiUrl, headers=header)
            print(commentornameEmojiReq.content)
            print('\n\n')

#没考虑回复一条评论，需完善
