"""
工具层：爬虫通用工具（日志初始化、时间格式化、异常重试）
"""
import requests
import matplotlib.pyplot as plt
from io import BytesIO
import re
import time
from config import user_Agent,qrurl,loginreferer,check_Sig_Referer,check_Sig_Cookie
class login:
    def ptqrToken(qrsig):
        n,i,e = len(qrsig),0,0
        while n > i:
            e += (e << 5) + ord(qrsig[i])
            i += 1
        return 2147483647 & e


    def QR():
        qrheaders = {"User-Agent": user_Agent}
        qrRequest=requests.get(qrurl,headers=qrheaders)
        qrimg=plt.imread(BytesIO(qrRequest.content))
        plt.axis('off')  # 隐藏x/y坐标轴
        plt.imshow(qrimg)
        plt.show()  # 显示画布
        ansHeader=qrRequest.headers['set-cookie']
        qrsig=str(re.search(r'(?<=qrsig=)[^;]+',ansHeader).group())
        return qrsig

    def qrlogin(qrsig):
        ptqrtoken1 = ptqrToken(qrsig)
        loginurl='https://xui.ptlogin2.qq.com/ssl/ptqrlogin?u1=https://qzs.qzone.qq.com/qzone/v5/loginsucc.html?para=izone&ptqrtoken='+str(ptqrtoken1)+'&ptredirect=0&h=1&t=1&g=1&from_ui=1&aid=549000912&daid=5&'
        loginheader={
            "User-Agent": user_Agent,
            "Referer": loginreferer
        }
        loginCookie={'qrsig': qrsig}#requests的cookies参数要求是字典格式（{"cookie名": "值"}）

        #ptqrtoke在变，也要用到qrsig计算
        resp=''
        t=1
        while resp != '登录成功' :#这边要每秒重复发送请求，直到get到登录成功，然后获取setcookie的ptsigx(有了这个ptsigx这样才能在check_sig这个包里获取p_skey)
            loginRequest=requests.get(loginurl,headers=loginheader,cookies=loginCookie)
            loginRequest.encoding = 'utf-8'
            resp=re.search('[\u4e00-\u9fa5]+',loginRequest.text).group() if re.search('[\u4e00-\u9fa5]+',loginRequest.text) else "未知状态"
            print(f'第{t}次尝试',resp)
            t+=1
            time.sleep(3)
        print(f'通过{t-1}次尝试登录成功')
        ptsigx=re.search('(?<=ptsigx=)[^&]+',loginRequest.text).group()
        uin=re.search('(?<=uin=)[^&]+',loginRequest.text).group()
        #ptsigx的正则提取：(?<=ptsigx=)[^&]+
        return ptsigx,uin

    #allow_redirects=False禁止重定向
    def get_P_skey(ptsigx,uin):
        #Set-Cookie: p_skey        Path=/;Domain=qzone.qq.com;Secure;
        #check_sig用http而非https：Secure是 Cookie 的安全属性,规则如下：仅当请求为HTTPS 加密连接时，服务端才会返回带Secure的 Cookie，且客户端仅会在 HTTPS 请求中携带该 Cookie；HTTP 明文请求中，服务端会直接屏蔽该 Cookie 的返回，客户端也不会接收。
        check_Sig_Url='https://ptlogin2.qzone.qq.com/check_sig?&uin='+str(uin)+'&ptsigx='+str(ptsigx)+'&s_url=https://qzs.qq.com/qzone/v5/loginsucc.html?para=izone&aid=549000912&daid=5&j_later=0'
        check_Sig_Header={
            'User-Agent': user_Agent,
            'Referer': check_Sig_Referer,
        }
        check_Sig_request=requests.get(check_Sig_Url,headers=check_Sig_Header,cookies=check_Sig_Cookie,allow_redirects=False)
        p_skey=re.search('(?<=p_skey=)[^;]+',check_Sig_request.headers.get('Set-Cookie', ''))
        return p_skey.group()

    def login1():
        qrsig=QR()#展示qr并存储qrsig
        ptsigx,uin=qrlogin(qrsig)#登陆状态确认，返回qtsigx
        p_Skey=get_P_skey(ptsigx,uin)
        print(p_Skey)


