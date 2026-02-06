import os.path

import requests
from src.qz_sp.config import nor_Referer,user_Agent,constellation_map,zodiacs,blood_type_map,marriage_status_map
import json
from datetime import datetime
def calculate_g_tk(P_skey: str) -> int:
    hash_num = 5381
    for char in P_skey:
        char_code = ord(char)
        hash_num += (hash_num << 5) + char_code
    g_tk = hash_num & 0x7fffffff
    return g_tk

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
        '年龄':profileData['age'] if profileData['age'] !=0 else '保密',
        '生日年份':profileData['birthyear'] if profileData['birthyear'] !=0 else '保密',
        '生日':profileData['birthday'],
        '生肖':zodiacs[(profileData['age'])%12] if profileData['age'] else '',
        '星座':constellation_map[profileData['constellation']],
        '现居国家':profileData['country'],
        '现居省份':profileData['province'],
        '现居城市':profileData['city'],
        '家乡国家':profileData['hco'],
        '家乡省份':profileData['hp'],
        '家乡城市':profileData['hc'],
        '血型':blood_type_map[int(profileData['bloodtype'])] if profileData['bloodtype'] else '',
        '更新时间':(datetime.fromtimestamp(profileData['ptimestamp'])).strftime("%Y-%m-%d %H:%M:%S") if profileData['ptimestamp'] else '',
        'ID':profileData['uin'],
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
    return profile

# def cre_PersonJson(profile:dict):
    # if os.path.exists('')
    # with open("user_info.json", "w", encoding="utf-8") as f:
    #     json.dump(user_info, f, ensure_ascii=False, indent=4)

if __name__ == '__main__':
    P_skey = 'CQ58GmvJrpoJECwpcD4vhZWUdKo82ePFP2CoEf393tA_'
    myUin = '2174283523'
    othUin = '2241929627'
    proSp(P_skey, myUin, othUin)
    # nickname,sex,age，birthyear，birthday，animalsign_type(知道岁数自己算)，constellation,country,province,city,hco,hp,hc,
    # bloodtype,ptimestamp,uin,marriage,desc,signature，career，company，mailname
    # mailcellphone，mailaddr，qzworkexp，qzeduexp