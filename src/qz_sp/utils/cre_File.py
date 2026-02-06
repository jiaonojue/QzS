import os
import json
def basic_CreFile(masterID,name,note=''):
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
    if os.path.exists(ProfileInfo+'/person.json'):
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