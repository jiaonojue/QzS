#抓包有点烦，下次吧，就二维码，每次先尝试二维码，获取的cookie存起来，如果已经有cookie了

#二维码地址
"""
https://xui.ptlogin2.qq.com/ssl/ptqrshow?appid=549000912&u1=https://qzs.qzone.qq.com/qzone/v5/loginsucc.html?para=izone

"""
#二维码有可能失效，但是不管了，请出现图片后立即扫描


#登陆包
"""
GET /ssl/ptqrlogin?u1=https%3A%2F%2Fqzs.qzone.qq.com%2Fqzone%2Fv5%2Floginsucc.html%3Fpara%3Dizone&ptqrtoken=1762706817&ptredirect=0&h=1&t=1&g=1&from_ui=1&ptlang=2052&action=0-0-1769766590507&js_ver=25112611&js_type=1&login_sig=D3JNEtgjrI41Hew3usQCEuc7kvMw2qhdYnO9X-iX*SfUmUZK3OA3bKYk4pKbl19j&pt_uistyle=40&aid=549000912&daid=5&&o1vId=5af4fe7ca64e2012bd9539f3925ad26b&pt_js_version=42f2bcc1 HTTP/1.1
Host: xui.ptlogin2.qq.com
Cookie: __aegis_uid=46007f000001d37c-36c0b7d2e071bcd2-6431; _qpsvr_localtk=0.9786016518696043; pgv_pvid=6621897541; pgv_info=ssid=s7047585098; pt2gguin=o2912718438; ETK=; superuin=o2912718438; RK=1PifpOcg/4; ptnick_2912718438=7171e794a8e688b732753339767771306572; ptcz=45c306993ae92689279b37c368589b45edf9bae9ca17408a35e53064e09daea8; uin=o2912718438; skey=@NnWTSrAbG; media_p_uin=2912718438; supertoken=320897891; superkey=i6el0HWkP0A0qUWVwcFmceKs1-rPY2z3*GHsKxLn7*A_; media_p_skey=6WWRGAvqGCIyZF4ky7b3xWlPouoXd2udNyFpStNgKN9G0fjrX1lfBgIChEwqioXjsbFra2dF33lufgxZhi8yVw; dlock=5_1769765936_1_; _qz_referrer=i.qq.com; pt_login_sig=D3JNEtgjrI41Hew3usQCEuc7kvMw2qhdYnO9X-iX*SfUmUZK3OA3bKYk4pKbl19j; pt_clientip=6833b7d2e071efa4; pt_serverip=3d877f00000139e5; pt_local_token=-257048802; uikey=fc936437e36b53f73db7193ed027d88e6098171965f3b9510bfa0afee00d8b21; pt_guid_sig=1dc264c841e288db5c5bbe8e39c9c07ebf2ffb7f7dbcdd98eebc899282922246; qrsig=fa8e6af4224dc237d4a2a72689f090649ba34e5edc336f94320d3a57ba6b4a862baf922c5f3f4ecf3c1a0d0a2e3b6b1a9d766d1b35846418e18901fa66f52f9d; pt_recent_uins=bd7cf021d6df3248dcee2db74fabc41b63740bdd5d8693b8a5971e85c3770aa56f134d5564a16c45fef4947e23403b87e15952275178fe36
Sec-Ch-Ua-Platform: "Windows"
Accept-Language: zh-CN,zh;q=0.9
Sec-Ch-Ua: "Not(A:Brand";v="8", "Chromium";v="144"
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36
Sec-Ch-Ua-Mobile: ?0
Accept: */*
Sec-Fetch-Site: same-origin
Sec-Fetch-Mode: no-cors
Sec-Fetch-Dest: script
Referer: https://xui.ptlogin2.qq.com/cgi-bin/xlogin?proxy_url=https%3A//qzs.qq.com/qzone/v6/portal/proxy.html&daid=5&&hide_title_bar=1&low_login=0&qlogin_auto_login=1&no_verifyimg=1&link_target=blank&appid=549000912&style=22&target=self&s_url=https%3A%2F%2Fqzs.qzone.qq.com%2Fqzone%2Fv5%2Floginsucc.html%3Fpara%3Dizone&pt_qr_app=%E6%89%8B%E6%9C%BAQQ%E7%A9%BA%E9%97%B4&pt_qr_link=http%3A//z.qzone.com/download.html&self_regurl=https%3A//qzs.qq.com/qzone/v6/reg/index.html&pt_qr_help_link=http%3A//z.qzone.com/download.html&pt_no_auth=1
Accept-Encoding: gzip, deflate, br
Connection: keep-alive


"""

#qrsig在二维码的get里，应该是二维码的编号校验之类的，在下一步获取登录是否成功时，cookie要带上他
#登录成功的包（即 二维码超时检验包）里提取出ptsigx,是获取p_skey的url里必带参数
#print登陆成功
#获取p_skey的url地址为：http://ptlogin2.qzone.qq.com/check_sig?pttype=1&uin=2912718438&service=ptqrlogin&nodirect=0&ptsigx=adccd39da3071ce0bb18702ae25cb12a028055ffb33daf9fa354240d2c47289c77f865499306b8c0a57ab58fc14422905c2e0ac608552507a43da9b04c131a4c32a8868d2d08356b4dd8a66a2da4abe0cea332fa7afdcb6ecf72893b352824f2c0fb8311e24bb420&s_url=https%3A%2F%2Fqzs.qzone.qq.com%2Fqzone%2Fv5%2Floginsucc.html%3Fpara%3Dizone&f_url=&ptlang=2052&ptredirect=100&aid=549000912&daid=5&j_later=0&low_login_hour=0&regmaster=0&pt_login_type=3&pt_aid=0&pt_aaid=16&pt_light=0&pt_3rd_aid=0
#然后用p_skey设置隐身时间
