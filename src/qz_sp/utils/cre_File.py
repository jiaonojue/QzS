import os
import json
from src.qz_sp.config import pu_Root
from datetime import datetime

def basic_CreFile(masterID,name,note=''): #这边的主人是只你要查看的人
    fil_Root='../../data/outputs/'+name+'('+note+'+'+masterID+')'#上层目录要从main的位置开始往上
    fil_Path={
        'Root':fil_Root,
        'Feed':fil_Root+'/Feed',
        'Album':fil_Root+'/Album',
        'ProfileInfo': fil_Root+'/ProfileInfo',
        'Emoji': fil_Root+'/Album/emoji',
        'AllComment':fil_Root+'/Album/allCommentPic',
        'AllFeedPic':fil_Root+'/Album/allFeedPic',
        'AllCommentAvatar':fil_Root+'/Album/allCommentAvatar',
    }
    if os.path.exists(fil_Path['Root']):
        print('已成功寻址 '+name+'('+note+'+'+masterID+')')
    else:
        for path1 in fil_Path.values():
            os.makedirs(path1,exist_ok=True)#exist_ok=True参数用于创建目录时，如果目录已经存在，则不会引发异常，而是直接返回成功
        print(name+'('+note+'+'+masterID+')'+'目录 已成功创建')
    return fil_Path

def cre_PersonJson(profile:dict,ProfileInfo):
    if os.path.exists(ProfileInfo+'/person.json') and os.path.getsize(ProfileInfo+'/person.json') > 0:
        with open(ProfileInfo+'/person.json','r',encoding='utf-8') as f:
            lastPerson=json.loads(f.read())
            if lastPerson!=profile:
                print('个人信息 需要更新')#我有一计，读取person文件，不一样则把旧的内容复制到新的文件离去，person永远之存储最新的
                with open(f'{ProfileInfo}/person(Eliminated_on_{datetime.now().strftime("%Y-%m-%d-%H-%M-%S")}).json', 'a', encoding='utf-8') as e:#a是追加模式，移动不了指针，r会清空
                    #淘汰的意思就是，从这个最新的淘汰到目前时间，person 里的是最新的，两次相邻淘汰时间则代表早的那个信息的持续时间
                    json.dump(profile, e, ensure_ascii=False, indent=4)
                with open(ProfileInfo + '/person.json', 'w', encoding='utf-8') as h:
                    json.dump(profile, h, ensure_ascii=False, indent=4)
                    print('个人信息 更新成功')

            else:
                print('个人信息 已校验,本次无需更新')
            return 1
    else:#不存在就创建json文件
        with open(ProfileInfo + '/person.json', 'a', encoding='utf-8') as e:
            json.dump(profile, e, ensure_ascii=False, indent=4)
        with open(f'{ProfileInfo}/person(First_recorded_on_{datetime.now().strftime("%Y-%m-%d-%H-%M-%S")}).json', 'a', encoding='utf-8') as g:
            json.dump(profile, g, ensure_ascii=False, indent=4)
        print('个人信息 创建成功')
    return 1

def cre_Avatar(imgdata,ProfileInfo):
    if os.path.exists(ProfileInfo+'/Avatar.jfif') and os.path.getsize(ProfileInfo+'/Avatar.jfif') > 0:
        with open(ProfileInfo+'/Avatar.jfif','rb') as f:#wb如果父级目录存在,但文件本身不存在,自动创建这个空文件
            lastAvatar=f.read()
            if lastAvatar!=imgdata:
                print('头像 需要更新')
                with open(f'{ProfileInfo}/Avatar(Eliminated_on_{datetime.now().strftime("%Y-%m-%d-%H-%M-%S")}).jfif', 'wb') as e:
                    e.write(imgdata)
                with open(ProfileInfo + '/Avatar.jfif', 'wb') as h:
                    h.write(imgdata)
                    print('头像 更新成功')
            else:
                print('头像 已校验,本次无需更新')
            return 1

    else:
        with open(ProfileInfo + '/Avatar.jfif', 'wb') as e:
            e.write(imgdata)
        with open(f'{ProfileInfo}/Avatar(First_recorded_on_{datetime.now().strftime("%Y-%m-%d-%H-%M-%S")}).jfif', 'wb') as g:
            g.write(imgdata)
        print('头像 创建成功')
    return 1

#每次用qr登录之后，都在log文件夹创建txt,在login中调用，每次都会更新qr登录后的pu
def cre_PU(uin,p_Skey):
    with open(pu_Root,'w',encoding='utf-8') as f:
        f.write(f'{uin}\n{p_Skey}')
        print('PU文件 已更新')

def creEmoji(url,name,path):
    pass