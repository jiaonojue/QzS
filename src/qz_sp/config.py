'''
│配置文件：存放QQ账号、请求头、存储路径等（硬编码全放这）
'''
user_Agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
qrurl='http://xui.ptlogin2.qq.com/ssl/ptqrshow?appid=549000912&e=2&l=M&s=3&d=72&v=4&t=0&daid=5&pt_3rd_aid=0'
loginreferer='https://xui.ptlogin2.qq.com/cgi-bin/xlogin?proxy_url=https://qzs.qq.com/qzone/v6/portal/proxy.html&daid=5&&hide_title_bar=1&low_login=0&qlogin_auto_login=1&no_verifyimg=1&link_target=blank&appid=549000912&style=22&target=self&s_url=https://qzs.qzone.qq.com/qzone/v5/loginsucc.html?para=izone&pt_qr_app=ææºQQç©ºé´&pt_qr_link=http://z.qzone.com/download.html&self_regurl=https://qzs.qq.com/qzone/v6/reg/index.html&pt_qr_help_link=http://z.qzone.com/download.html&pt_no_auth=1'
check_Sig_Referer = 'https://qq.com/'
check_Sig_Cookie = {'_qpsvr_localtk': '0'}
invisible_Url = 'https://user.qzone.qq.com/proxy/domain/w.qzone.qq.com/cgi-bin/tfriend/cgi_set_visitor_hidelist'
