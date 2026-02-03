from utils.login import Login
from utils.invisible import Invisible

if __name__ == '__main__':
    p_Skey,uin=Login()
    Invisible(uin,p_Skey)