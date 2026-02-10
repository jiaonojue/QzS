import os
import json
from src.qz_sp.config import pu_Root
def basic_CreFile(masterID,name,note=''): #这边的主人是只你要查看的人
    fil_Root='../../data/outputs/'+name+'('+note+'+'+masterID+')'#上层目录要从main的位置开始往上
    fil_Path={
        'Root':fil_Root,
        'Feed':fil_Root+'/Feed',
        'Album':fil_Root+'/Album',
        'ProfileInfo': fil_Root+'/ProfileInfo',
        'Emoji': fil_Root+'/Album/emoji',
        'AllCommen':fil_Root+'/Album/allCommen',
        'AllFeedPic':fil_Root+'/Album/allFeedPic',
    }
    for path1 in fil_Path.values():
        os.makedirs(path1,exist_ok=True)#exist_ok=True参数用于创建目录时，如果目录已经存在，则不会引发异常，而是直接返回成功
    return fil_Path

def cre_PersonJson(profile:dict,ProfileInfo):
    if os.path.exists(ProfileInfo+'/person.json') and os.path.getsize(ProfileInfo+'/person.json') > 0:
        with open(ProfileInfo+'/person.json','r',encoding='utf-8') as f:
            lastPerson=json.loads(f.read())
            if lastPerson!=profile:
                with open(ProfileInfo+'/person.json', 'a', encoding='utf-8') as e:
                    json.dump(profile, e, ensure_ascii=False, indent=4)
                    return
            else:
                return
    else:
        with open(ProfileInfo + '/person.json', 'a', encoding='utf-8') as e:
            json.dump(profile, e, ensure_ascii=False, indent=4)
            return

#每次用qr登录之后，都在log文件夹创建txt,在login中调用，每次都会更新qr登录后的pu
def cre_PU(uin,p_Skey):
    with open(pu_Root,'w',encoding='utf-8') as f:
        f.write(f'{uin}\n{p_Skey}')

