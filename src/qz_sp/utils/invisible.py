import requests
import re
from datetime import datetime,timedelta
from src.qz_sp.config import user_Agent,invisible_Url

def Invisible(uin,p_skey):
    begin_time = str(datetime.now().timestamp())
    end_time = str((datetime.now() + timedelta(seconds=3600)).timestamp())
    headers={
        "User-Agent": user_Agent
    }
    cookie={
        'uin':'o'+uin,
        'p_skey':p_skey
    }
    data='uin='+uin+'&action=2&hidetime_flag=2&begin_time='+begin_time+'&end_time='+end_time
    try:
        a = requests.post(url=invisible_Url,data=data,headers=headers,cookies=cookie)
        a.encoding = "utf-8"

        flag0 = re.search('(?<=message":")[^"]+', a.text).group()  # 匹配massage是否返回的操作成功\
        if flag0 == '操作成功':
            begin_time = datetime.fromtimestamp(int((re.search('(?<="begin_time":)[^,]+', a.text).group())))
            end_time = datetime.fromtimestamp(int((re.search('(?<="end_time":)[^}]+', a.text).group())))
            print(f'{flag0}，隐身时间段 {begin_time} 到 {end_time}')
            return 1
        elif flag0 == '请先登录':
            print('uin和p_Skty已过期')
            return 0
    except Exception as e:
        print(e)



