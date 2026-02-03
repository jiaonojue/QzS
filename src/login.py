import requests
import matplotlib.pyplot as plt
from io import BytesIO
import re
import time


user_Agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
qrurl='http://xui.ptlogin2.qq.com/ssl/ptqrshow?appid=549000912&e=2&l=M&s=3&d=72&v=4&t=0&daid=5&pt_3rd_aid=0'
qrheaders={"User-Agent": user_Agent}
loginreferer='https://xui.ptlogin2.qq.com/cgi-bin/xlogin?proxy_url=https://qzs.qq.com/qzone/v6/portal/proxy.html&daid=5&&hide_title_bar=1&low_login=0&qlogin_auto_login=1&no_verifyimg=1&link_target=blank&appid=549000912&style=22&target=self&s_url=https://qzs.qzone.qq.com/qzone/v5/loginsucc.html?para=izone&pt_qr_app=ææºQQç©ºé´&pt_qr_link=http://z.qzone.com/download.html&self_regurl=https://qzs.qq.com/qzone/v6/reg/index.html&pt_qr_help_link=http://z.qzone.com/download.html&pt_no_auth=1'

def ptqrToken(qrsig):
    n,i,e = len(qrsig),0,0
    while n > i:
        e += (e << 5) + ord(qrsig[i])
        i += 1
    return 2147483647 & e


def QR():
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
        resp=re.search('[\u4e00-\u9fa5]+',loginRequest.text).group()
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
    check_Sig_Referer='https://qq.com/'
    check_Sig_Header={
        'User-Agent': user_Agent,
        'Referer': check_Sig_Referer,

    }
    check_Sig_Cookie={'_qpsvr_localtk':'0'}
    check_Sig_request=requests.get(check_Sig_Url,headers=check_Sig_Header,cookies=check_Sig_Cookie,allow_redirects=False)
    p_skey=re.search('(?<=p_skey=)[^;]+',check_Sig_request.headers.get('Set-Cookie', ''))
    return p_skey.group()

def login():
    qrsig=QR()#展示qr并存储qrsig
    ptsigx,uin=qrlogin(qrsig)#登陆状态确认，返回qtsigx
    p_Skey=get_P_skey(ptsigx,uin)
    print(p_Skey)

if __name__=='__main__':
    login()