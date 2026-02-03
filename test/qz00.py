'''
1.隐身访问
2.抓取周期
3.图形化页面
4.刷浏览量
5.一键全爬，分别爬取（说说，动态，照片，日志，点赞好友信息）
6.数据分析（发贴日期汇总，点赞数汇总）
7.切换访客账号（虽然已经隐身了）
'''

#uin登录的账号前面加一个o
#p_skey生成校验码g_tk的入参


#计算gtk
def calculate_g_tk(pskey: str) -> int:
    """
    转换C#的g_tk哈希计算逻辑
    :param pskey: 输入的p_skey字符串
    :return: 计算后的g_tk值
    """
    hash_num = 5381  # 初始哈希值，对应C#的long hash = 5381
    for char in pskey:
        # 取字符的ASCII/Unicode码值，对应C#的p_skey[i]
        char_code = ord(char)
        # 核心运算：hash += (hash << 5) + 字符码值，与C#逻辑完全一致
        hash_num += (hash_num << 5) + char_code
    # ...与0x7fffffff按位与，保留31位正整数，对应C#的hash & 0x7fffffff
    g_tk = hash_num & 0x7fffffff
    return g_tk

#修改隐身时间
"""
POST /proxy/domain/w.qzone.qq.com/cgi-bin/tfriend/cgi_set_visitor_hidelist?&g_tk=190882931 HTTP/2
Host: user.qzone.qq.com
Cookie: uin=o2912718438; p_skey=byCaRhAqEnymBLF-qiacmElOUZJsmSiYYQ04SZcd3sI_
9 : 
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Sec-Fetch-Site: none
Sec-Fetch-Mode: navigate
Sec-Fetch-User: ?1
Sec-Fetch-Dest: document
Accept-Encoding: gzip, deflate, br
Priority: u=0, i
Content-Length: 81

uin=2912718438&action=2&hidetime_flag=2&begin_time=1769699900&end_time=1769721600
"""


import requests


#pk昨天是byCaRhAqEnymBLF-qiacmElOUZJsmSiYYQ04SZcd3sI_
#说明每次登录cookie肯定不一样，你忘记写登录函数了
#可以直接二维码登录，对吗？
#算了，还是账户密码登录吧
#抓包有点烦，下次吧，就二维码，每次先尝试二维码，获取的cookie存起来，如果已经有cookie了

headers={
    "Cookie": "uin=o2912718438; p_skey=waERqBtgLvc0xW3wYyjIljqWkmnbmlUBDp*LBKKgQQk_",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-User": "?1",
    "Sec-Fetch-Dest": "document",
    "Accept-Encoding": "gzip, deflate, br",
    "Priority": "u=0, i"}

url='https://user.qzone.qq.com/proxy/domain/w.qzone.qq.com/cgi-bin/tfriend/cgi_set_visitor_hidelist?&g_tk=190882931'
data='uin=2912718438&action=2&hidetime_flag=2&begin_time=1769699900&end_time=1769751600'
a = requests.post(url=url,data=data,headers=headers)
a.encoding = "utf-8"
print(a.status_code)
print(a.text)



