import os.path
import requests
from src.qz_sp.config import nor_Referer,user_Agent,constellation_map,zodiacs,blood_type_map,marriage_status_map
import json
from datetime import datetime
from lxml import etree
import requests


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


def contSp(P_skey, myUin, othUin):  # 返回的第一行是备注名，接下去全是content
    header = {
        'User-Agent': user_Agent,
        'Referer': nor_Referer,
    }
    cookie = {
        'p_skey': P_skey,
        'uin': 'o' + myUin

    }
    url = 'https://user.qzone.qq.com/proxy/domain/ic2.qzone.qq.com/cgi-bin/feeds/feeds_html_module?i_uin=' + othUin + '&i_login_uin=' + myUin + '&MORE_FEEDS_CGI=http://ic2.s8.qzone.qq.com/cgi-bin/feeds/feeds_html_act_all'
    fir_Feeds = requests.get(url, headers=header, cookies=cookie)
    fir_Feeds.encoding = 'utf-8'  # 避免中文乱码
    feed_Html = etree.HTML(fir_Feeds.text)
    fct_TimeTag=feed_Html.xpath('//*[@id="host_home_feeds"]/li/@id')
    note=feed_Html.xpath(f'//*[@id="{fct_TimeTag[0]}"]/div[1]/div[4]/div[1]/a/text()')[0]
    thread=[i.replace("fct", "") for i in fct_TimeTag if i]
    for n in thread:
        con=''.join(feed_Html.xpath(f'//*[@id="feed{n}"]/div[1]/text()')).replace('\u200b', '<br>')#提取的是fct_2211,con要的是feed_2241
        print(con,'\n')
    print('已成功获取 动态内容')
    return note




# def personJson(P_skey,myUin,othUin,ProfileInfo):
#     profile=proSp(P_skey, myUin, othUin)
#     cre_PersonJson(profile,ProfileInfo)