# '''
# 可视化页面
# 打包成程序
# '''
# '''
#
# 1.隐身访问
# 2.抓取周期
# 3.图形化页面
# 4.刷浏览量
# 5.一键全爬，分别爬取（说说，动态，照片，日志，点赞好友信息）
# 6.数据分析（发贴日期汇总，点赞数汇总）
# 7.切换访客账号（虽然已经隐身了）
# '''
#
#
#
#
#
#
#
#
#
#
# # import requests
# # import matplotlib.pyplot as plt
# # from io import BytesIO
# # import re
# # import time
# #
# #
# # user_Agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
# # def ptqrToken(qrsig):
# #     n,i,e = len(qrsig),0,0
# #     while n > i:
# #         e += (e << 5) + ord(qrsig[i])
# #         i += 1
# #     return 2147483647 & e
# #
# #
# # qrurl='http://xui.ptlogin2.qq.com/ssl/ptqrshow?appid=549000912&e=2&l=M&s=3&d=72&v=4&t=0&daid=5&pt_3rd_aid=0'
# # qrheaders={"User-Agent": user_Agent}
# # qrRequest=requests.get(qrurl,headers=qrheaders)
# # qrimg=plt.imread(BytesIO(qrRequest.content))
# # plt.axis('off')  # 隐藏x/y坐标轴
# # plt.imshow(qrimg)
# # plt.show()  # 显示画布
# # ansHeader=qrRequest.headers['set-cookie']
# # qrsig=re.search(r'(?<=qrsig=)[^;]+',ansHeader).group()
# #
# # loginCookie={"Cookie": 'qrsig='+qrsig}
# #
# # #ptqrtoke在变，也要用到qrsig计算
# # loginRequest=''
# # t=0
# # while '登录成功' not in loginRequest:#这边要每秒重复发送请求，直到get到登录成功，然后获取setcookie的ptsigx(有了这个ptsigx这样才能在check_sig这个包里获取p_skey)
# #
# #     ptqrtoken1=ptqrToken(qrsig)
# #     loginurl='http://xui.ptlogin2.qq.com/ssl/ptqrlogin?u1=https://qzs.qzone.qq.com/qzone/v5/loginsucc.html?para=izone&ptqrtoken='+str(ptqrtoken1)+'&ptredirect=0&h=1&t=1&g=1&from_ui=1&aid=549000912&daid=5&'
# #     loginreferer='https://xui.ptlogin2.qq.com/cgi-bin/xlogin?proxy_url=https://qzs.qq.com/qzone/v6/portal/proxy.html&daid=5&&hide_title_bar=1&low_login=0&qlogin_auto_login=1&no_verifyimg=1&link_target=blank&appid=549000912&style=22&target=self&s_url=https://qzs.qzone.qq.com/qzone/v5/loginsucc.html?para=izone&pt_qr_app=ææºQQç©ºé´&pt_qr_link=http://z.qzone.com/download.html&self_regurl=https://qzs.qq.com/qzone/v6/reg/index.html&pt_qr_help_link=http://z.qzone.com/download.html&pt_no_auth=1'
# #     loginheader={
# #
# #         "User-Agent": user_Agent,
# #         "Referer": loginreferer
# #     }
# #     loginRequest=requests.get(loginurl,cookies=loginCookie)
# #     print(loginRequest.text,'第',t,'次''还未登录请稍等')
# #     t+=1
# #     time.sleep(1)
# # print(loginRequest.text)
# #
# #
# #
# #
# #
# #
# #
# #
# #
# #
# #
# # # GET /ssl/ptqrlogin?u1=https://qzs.qzone.qq.com/qzone/v5/loginsucc.html?para=izone&ptqrtoken=1346494413&login_sig=shIz76hHg5pTgEvHBomx0aHuFT-2o-m5u-3qleWN8876Utnmr9c7Vwt3c-C5CVsH&ptredirect=0&h=1&t=1&g=1&from_ui=1&aid=549000912&daid=5& HTTP/1.1
# # # Host: xui.ptlogin2.qq.com
# # # Cookie: qrsig=5741b2be659119336e307a325e4e498ad4fefbae8cad960b49a6791bda1c4f86fe7afe5793e98c189091793b0abe9f0c5a8427a49c29fb9a1e20c291ca503f11
# # # Sec-Ch-Ua-Platform: "Windows"
# # # Accept-Language: zh-CN,zh;q=0.9
# # # Sec-Ch-Ua: "Not(A:Brand";v="8", "Chromium";v="144"
# # # User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36
# # # Sec-Ch-Ua-Mobile: ?0
# # # Accept: */*
# # # Sec-Fetch-Site: same-origin
# # # Sec-Fetch-Mode: no-cors
# # # Sec-Fetch-Dest: script
# # # Referer: https://xui.ptlogin2.qq.com/cgi-bin/xlogin?proxy_url=https%3A//qzs.qq.com/qzone/v6/portal/proxy.html&daid=5&&hide_title_bar=1&low_login=0&qlogin_auto_login=1&no_verifyimg=1&link_target=blank&appid=549000912&style=22&target=self&s_url=https%3A%2F%2Fqzs.qzone.qq.com%2Fqzone%2Fv5%2Floginsucc.html%3Fpara%3Dizone&pt_qr_app=%E6%89%8B%E6%9C%BAQQ%E7%A9%BA%E9%97%B4&pt_qr_link=http%3A//z.qzone.com/download.html&self_regurl=https%3A//qzs.qq.com/qzone/v6/reg/index.html&pt_qr_help_link=http%3A//z.qzone.com/download.html&pt_no_auth=1
# # # Accept-Encoding: gzip, deflate, br
# # # Connection: keep-alive
# #
# #
# #
# # '''
# # GET /check_sig?&uin=2912718438&ptsigx=a462a346720c6489f3bb92d8c3565e5f31fad66cfe51891c14cd771b1a14359206fc4573a8de409372d4f51e6fd3e1829702a375c65d455b7a3a5861f2382f22aa09265ae9db23e2024abf89ee59f3b49e1b75be0f22ad9d&s_url=https://qzs.qq.com/qzone/v5/loginsucc.html?para=izone&aid=549000912&daid=5&j_later=0 HTTP/1.1
# # Host: ptlogin2.qzone.qq.com
# # Cookie:_qpsvr_localtk=0
# # Sec-Ch-Ua: "Not(A:Brand";v="8", "Chromium";v="144"
# # Sec-Ch-Ua-Mobile: ?0
# # Sec-Ch-Ua-Platform: "Windows"
# # Accept-Language: zh-CN,zh;q=0.9
# # Upgrade-Insecure-Requests: 1
# # User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36
# # Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
# # Sec-Fetch-Site: same-site
# # Sec-Fetch-Mode: navigate
# # Sec-Fetch-Dest: iframe
# # Referer: https://qq.com/
# # Accept-Encoding: gzip, deflate, br
# # Priority: u=0, i
# # Connection: keep-alive
# #
# #
# #
# # '''
# # def calculate_g_tk(pskey: str) -> int:
# #     """
# #     转换C#的g_tk哈希计算逻辑
# #     :param pskey: 输入的p_skey字符串
# #     :return: 计算后的g_tk值
# #     """
# #     hash_num = 5381  # 初始哈希值，对应C#的long hash = 5381
# #     for char in pskey:
# #         # 取字符的ASCII/Unicode码值，对应C#的p_skey[i]
# #         char_code = ord(char)
# #         # 核心运算：hash += (hash << 5) + 字符码值，与C#逻辑完全一致
# #         hash_num += (hash_num << 5) + char_code
# #     # ...与0x7fffffff按位与，保留31位正整数，对应C#的hash & 0x7fffffff
# #     g_tk = hash_num & 0x7fffffff
# #     print(g_tk)
# # calculate_g_tk('yESev9CPLLSJ9tExoZ0KC1wGnGLZ3sd3EiYbYoKzqEM_')
# import requests
#
#
# #pk昨天是byCaRhAqEnymBLF-qiacmElOUZJsmSiYYQ04SZcd3sI_
# #说明每次登录cookie肯定不一样，你忘记写登录函数了
# #可以直接二维码登录，对吗？
# #算了，还是账户密码登录吧
# #抓包有点烦，下次吧，就二维码，每次先尝试二维码，获取的cookie存起来，如果已经有cookie了
#
# headers={
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome",
# }
# cookie={
#     'uin':'o2174283523',
#     'p_skey':'yESev9CPLLSJ9tExoZ0KC1wGnGLZ3sd3EiYbYoKzqEM_'
# }
# url='https://user.qzone.qq.com/proxy/domain/w.qzone.qq.com/cgi-bin/tfriend/cgi_set_visitor_hidelist'
# #这边有个gtk,&g_tk=190882931,不改一直返回的号和登录的号不一致
# #g_tk无用参数
#
#
# import re
# from datetime import  datetime
# # data='uin=2174283523&action=2&hidetime_flag=2&begin_time=1769699962&end_time=1769751600'
# # a = requests.post(url=url,data=data,headers=headers,cookies=cookie)
# # a.encoding = "utf-8"
# #
# # flag0=re.search('(?<=message":")[^"]+',a.text).group()#匹配massage是否返回的操作成功
# # begin_time=datetime.fromtimestamp(int((re.search('(?<="begin_time":)[^,]+',a.text).group())))
# # end_time=datetime.fromtimestamp(int((re.search('(?<="end_time":)[^}]+',a.text).group())))
# # print(f'{flag0}\n隐身时间段{begin_time}到{end_time}')
# import requests
# import re
# from datetime import datetime,timedelta
# from src.qz_sp.config import user_Agent,invisible_Url
# def Invisible(uin,p_skey):
#     begin_time = str(datetime.now().timestamp())
#     end_time = str((datetime.now() + timedelta(seconds=3600)).timestamp())
#     headers={
#         "User-Agent": user_Agent
#     }
#     cookie={
#         'uin':'o'+uin,
#         'p_skey':p_skey
#     }
#     data='uin='+uin+'&action=2&hidetime_flag=2&begin_time='+begin_time+'&end_time='+end_time
#
#     a = requests.post(url=invisible_Url,data=data,headers=headers,cookies=cookie)
#     a.encoding = "utf-8"
#
#     # flag0 = re.search('(?<=message":")[^"]+', a.text).group()  # 匹配massage是否返回的操作成功
#     # begin_time = datetime.fromtimestamp(int((re.search('(?<="begin_time":)[^,]+', a.text).group())))
#     # end_time = datetime.fromtimestamp(int((re.search('(?<="end_time":)[^}]+', a.text).group())))
#     # print(f'{flag0}\n隐身时间段{begin_time}到{end_time}')
#     print(a.text)
# Invisible('2174283523','E9ofSetUykktwFOp6fde*BPw-sZ4sEpl3sO6MPmWDg8_')
#
#
#
#
#
# # from datetime import  datetime,timedelta
# # print(int((datetime.now()).timestamp()))
# # print(int((datetime.now()+ timedelta(seconds=3600)).timestamp()))




'''
总结一下吧，先把个人资料扒下来存储到个人资料那个文件夹，这是一个单独的Python脚本，不需要多次执行，
每个markdown文档最上面是个人信息，然后先爬取发帖时间，接着把帖子内容给扒下来，帖子内容里把emoji请求下载到相册文件，
然后在帖子内部调用，之后把这个帖子的几张图片，视频下载到相册所有动态图片，同样添加到帖子内容里面，
然后就是读取浏览次数和点赞那一整行，把点赞列表建立一个字典存储到json文件，同时把浏览和点赞人数添加到图片下面的markdown文档里面，
然后再把所有的single reply爬下来，逐条生成到markdown文件里面，并且存储一个字典到评论点json文件，
这两个json文件可以用来数据分析谁一直在关注谁评论最多之类的
'''


# <div style="display: flex; align-items: center; gap: 12px;">
#   <img src="../../ProfileInfo/Avatar.png" alt="Avatar" style="width: 50px; height: 50px; border-radius: 50%;">
#   <div>
#     <span style='font-size:17px'>masterNum</span>#1
#     <br>
#     <span style="color: #999; font-size: 14px;">postTime</span>#2
#   </div>
# </div>
#
# ## 结束了![e401182](../../Album/emoji/e401182.gif)<br>终于。。终于。。可以。。睡觉去了。。。![e400874](../../Album/emoji/e400874.gif)#3
#
#
# ![1770069136psc1](../../Album/allFeedPic/pime+psci.png)#4
# ![1770069136psc2](../../Album/allFeedPic/ptime+psci.png)#5
# #### <br><br>浏览255次<br><br>小爷张心豪、徐恩平、邵宇、蔡亦杰、邵淼、你别总灰萌萌、当少爷好累、月亮不睡我要睡、Mickey、Mr.bc、小梁娃、会是个好梦、！？、晓何 才露ʌ、ai!、雪清玉瘦、伏愚子、、是华华呀.、🫵等30人觉得很赞 #6
#
# <div style="display: flex; align-items: center; gap: 12px;">
#   <img src="../../Album/allCommen/com1Num.png" alt="com1Num" style="width: 30px; height: 30px; border-radius: 50%;">#7
#   <div>
#     <span style='font-size:17px'>forevermore  :寄来喝点</span>
#     <br>
#     <span style="color: #999; font-size: 14px;">c1Time</span>#8
#   </div>
# </div>
#
# <br>#9
#
# <div style="display: flex; align-items: center; gap: 12px;">
#   <img src="../../ProfileInfo/Avatar.png" alt="Avatar" style="width: 30px; height: 30px; border-radius: 50%;">
#   <div>
#     <span style='font-size:17px'>com2Id</span> <span style="color: #999; font-size: 14px;"> 回复 </span> <span style='font-size:17px'>com3Id :</span> <img src="../../Album/emoji/e10426.gif" alt="e10426">#10
#     <br>
#     <span style="color: #999; font-size: 14px;">c2Time</span>#11
#   </div>
# </div>




