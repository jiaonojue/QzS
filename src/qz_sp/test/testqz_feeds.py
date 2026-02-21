"""
1.获取ID（备注+qq号）+个人资料+头像
2.获取相册
3.获取动态（图文浏览数）
4.获取点赞的人的id（qq号）
5.动态有地区把地区也爬下来
6.爬评论
7.输出到output文件夹，规则为
id(备注+qq号)-动态-日期-动态内容/pic/点赞数浏览数点赞人动态地区（浏览和地区放content)/评论（JSON格式）
        -相册
        -个人资料（JSON格式）+头像

"""



'''
output/
├── id(备注+qq号)-动态-日期/
│   ├── 动态内容.txt
│   ├── pic/（图片文件夹）
│   ├── 点赞人.json（点赞用户列表）
│   └── 评论.json（评论数据）
├── 相册/
│   └── 照片文件
└── 个人资料.json（用户信息）
'''


#url里 有个filter参数，可能可以筛选图片之类的，明天试一试
'''
filter=all	all/photo/text/video	内容过滤类型，all表示不过滤，返回所有类型内容；可指定 photo（仅图片）、text（仅文字说说）、video（仅视频）缩小返回范围
start=40	数字（0/10/20/40...）	分页起始偏移量，类似数据库的offset，表示从第 N 条数据开始返回；比如 start=40 就是跳过前 40 条，从第 41 条开始取
count=10	数字（10/20/50）	每页获取的条数，类似数据库的limit，QQ 空间接口默认限制最大 count=20，传太大会被后台强制改为 10，爬虫翻页需按start += count递增
'''
#url里面有个g_tk，应该也是必要参数


#今天昨天前天要换成具体的日期
#emoji存储只要24*24即可
#评论图片在trueSrc里面
#动态时间标签class=" ui-mr8 state"，回复时间标签class=" ui-mr10 state"
#动态内容标签class="f-info"
#动态图片直接xp抓地址url即可
#动态内容/html/body/div[1]/div[1]/ul/li[！！！！这边填写当前页面第几条？这是第一次连着他主页的请求，后面抓的包可能不一样]/div[2]/div/div[1]

'''
测试例子选这一条：

翟常喆
1月30日 07:51


'''

"""GET /proxy/domain/ic2.qzone.qq.com/cgi-bin/feeds/feeds_html_module?i_uin=2241929627&i_login_uin=2174283523&MORE_FEEDS_CGI=http://ic2.s8.qzone.qq.com/cgi-bin/feeds/feeds_html_act_all HTTP/2
Host: user.qzone.qq.com
Cookie: uin=o2174283523; p_skey=9evkJrl62X8qh7zI2rle1jXtqZMDhII3*zsuDqXZrkk_
Sec-Ch-Ua: "Not(A:Brand";v="8", "Chromium";v="144"
Sec-Ch-Ua-Mobile: ?0
Sec-Ch-Ua-Platform: "Windows"
Accept-Language: zh-CN,zh;q=0.9
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Sec-Fetch-Site: same-origin
Sec-Fetch-Mode: navigate
Sec-Fetch-Dest: iframe
Referer: https://qq.com
"""

from src.qz_sp.config import nor_Referer,user_Agent,constellation_map,zodiacs,blood_type_map,marriage_status_map

from lxml import etree
import requests
def contSp(P_skey,myUin,othUin):#返回的第一行是备注名，接下去全是content
    header={
        'User-Agent': user_Agent,
        'Referer': nor_Referer,
    }
    cookie={
        'p_skey':P_skey,
        'uin':'o'+myUin

    }
    url='https://user.qzone.qq.com/proxy/domain/ic2.qzone.qq.com/cgi-bin/feeds/feeds_html_module?i_uin='+othUin+'&i_login_uin='+myUin+'&MORE_FEEDS_CGI=http://ic2.s8.qzone.qq.com/cgi-bin/feeds/feeds_html_act_all'
    fir_Feeds=requests.get(url,headers=header,cookies=cookie)
    fir_Feeds.encoding = 'utf-8'  # 避免中文乱码
    feed_Html=etree.HTML(fir_Feeds.text)
    note=feed_Html.xpath('//*[@id="fct_2241929627_311_0_1770392236_0_1"]/div[1]/div[4]/div[1]/a/text()')[0]
    # con1=feed_Html.xpath("//*[contains(@class, 'ui-mr8')]/text()")
    # ---->[' 11:26', '昨天 17:41', '昨天 00:08', '前天 13:05', '前天 05:52', '2月2日 23:42', '2月1日 01:27', '1月31日 00:05', '1月30日 07:51', '1月29日 23:06']

    #内容 //*[@id="feed_2241929627_311_0_1770095159_0_1"]/div[1]
    #图片 //*[@id="hex_2241929627_311_0_1770095159_0_1"]/div/div/div[2]/a/img
    #浏览数 //*[@id="fct_2241929627_311_0_1770095159_0_1"]/div[3]/div[1]/a
    #点赞 //*[@id="fct_2241929627_311_0_1770095159_0_1"]/div[3]/div[3]/div[2]
    #先提取所有时间，在转换成时间戳，然后根据相对路径匹配动态内容和图片


    #不对不对，这里有整个页面的时间，host_home_feeds，然后f-single f-s-s里面是每个帖子
    #['fct_2241929627_311_0_1770261983_0_1', 'fct_2241929627_311_0_1770198060_0_1', 'fct_2241929627_311_0_1770134900_0_1', 'fct_2241929627_311_0_1770095159_0_1', 'fct_2241929627_311_0_1770069136_0_1', 'fct_2241929627_311_0_1770046965_0_1', 'fct_2241929627_311_0_1769880454_0_1', 'fct_2241929627_311_0_1769789156_0_1', 'fct_2241929627_311_0_1769730673_0_1', 'fct_2241929627_311_0_1769699176_0_1']
    thread=[i.replace("fct", "") for i in feed_Html.xpath('//*[@id="host_home_feeds"]/li/@id') if i]
    for n in thread:
        con=''.join(feed_Html.xpath(f'//*[@id="feed{n}"]/div[1]/text()')).replace('\u200b', '<br>')#提取的是fct_2211,con要的是feed_2241
        print(con,'\n')

    #因为有emoji,所以要不就直接用md格式保存吧
    #那个md格式见test000.py
    #工作流出问题了，应该先把数据爬下来再整理成可见格式
    #s=json.dumps(x, indent=2,ensure_ascii=False)

    #爬到的文件有修改就新建一个文件，不要原地修改
if __name__=='__main__':
    P_skey='kQZ*r1XOKWanK-h3Qo3MkkPyihHT1SWOAp27VzNs6Ho_'
    myUin='2174283523'
    othUin='2241929627'
    contSp(P_skey, myUin, othUin)
