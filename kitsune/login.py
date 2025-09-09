from HD.HD登录 import *
from .logger import logger
from datetime import datetime
from zoneinfo import ZoneInfo

class Login:
    def __init__(self):
        self.login_ret = False
        self.boolean = False
        self.ret = None
        self.text = ""
    def set_dll_path(self, path):
        HD_Path(path)
        return self
    def login(self, account: str, password: str, appname: str = "", lparam: str = "", autoupdate: bool = False,
              showmanship: bool = False):
        self.ret = HD登录_登录(account, password, appname, lparam, autoupdate, showmanship)
        if self.ret > 0:
            self.login_ret = True
            self.text = "登录成功 当前版本号："
            return self
        else:
            self.login_ret = False
            self.text = "登录失败，请检查代码， 返回值："

            return self

    def get_points(self):
        self.ret = HD登录_获取最近登录点数()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取最近登录点数成功 当前剩余："
        else:
            self.boolean = False
            self.text = "获取最近登录点数失败，请检查代码，返回值："

        return self
    def get_point(self):
        self.ret = HD登录_获取点数()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取登录点数成功 当前剩余："
        else:
            self.boolean = False
            self.text = "获取登录点数失败，请检查代码，返回值："

        return self
    def get_timestamp(self):
        self.ret = HD登录_获取最近登录时间()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取最近最近登录时间戳成功 最近登录时间戳："
        else:
            self.boolean = False
            self.text = "获取最近最近登录时间戳失败，请检查代码，返回值："
        return self
    def get_times(self):
        ret_time = HD登录_获取最近登录时间()
        beijing_time = datetime.fromtimestamp(ret_time, tz=ZoneInfo("Asia/Shanghai"))
        # 转为常见的字符串格式（YYYY-MM-DD HH:MM:SS）
        self.ret = beijing_time.strftime("%Y-%m-%d %H:%M:%S")
        if self.ret is not None:
            self.boolean = True
            self.text = "获取最近最近登录时间成功 最近登录时间："
        else:
            self.boolean = False
            self.text = "获取最近最近登录时间失败，请检查代码，返回值："
        return self

    def get_open_max(self):
        self.ret = HD登录_获取最大多开数()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取最大多开数成功 最大多开数："
        else:
            self.boolean = False
            self.text = "获取最大多开数失败，请检查代码，返回值："
        return self

    def get_version(self):
        self.ret = HD登录_获取版本号()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取版本号成功 当前插件版本号："
        else:
            self.boolean = False
            self.text = "获取版本号失败，请检查代码，返回值："
        return self
    def print(self):
        if self.login_ret:
            print(self.text + f"{self.ret}")
            return self.ret
        else:
            print(self.text + f"{self.ret}")
            return self.ret

    # def info(self):
    #     if self.login_ret:
    #         logger.info(self.text)
    #         return self.ret
    #     else:
    #         logger.error(self.text)
    #         return self.ret

    def debug(self):
        if self.login_ret:
            logger.debug(self.text + f" {self.ret}")
            return self.ret
        else:
            logger.error(self.text + f"{self.ret}")
            return self.ret
class 登录模块:
    def __init__(self):
        self.login_ret = False
        self.boolean = False
        self.ret = None
        self.text = ""
    def 设置dll路径(self, path):
        HD_Path(path)
        return self
    def 登录插件(self, account: str, password: str, appname: str = "", lparam: str = "", autoupdate: bool = False,
              showmanship: bool = False):
        self.ret = HD登录_登录(account, password, appname, lparam, autoupdate, showmanship)
        if self.ret > 0:
            self.login_ret = True
            self.text = "登录成功 当前版本号："
            return self
        else:
            self.login_ret = False
            self.text = "登录失败，请检查代码， 返回值："

            return self

    def 获取最近登录点数(self):
        self.ret = HD登录_获取最近登录点数()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取最近登录点数成功 当前剩余："
        else:
            self.boolean = False
            self.text = "获取最近登录点数失败，请检查代码，返回值："

        return self
    def 获取点数(self):
        self.ret = HD登录_获取点数()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取登录点数成功 当前剩余："
        else:
            self.boolean = False
            self.text = "获取登录点数失败，请检查代码，返回值："

        return self
    def 获取最近登录时间戳(self):
        self.ret = HD登录_获取最近登录时间()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取最近最近登录时间戳成功 最近登录时间戳："
        else:
            self.boolean = False
            self.text = "获取最近最近登录时间戳失败，请检查代码，返回值："
        return self
    def 获取最近登录时间(self):
        ret_time = HD登录_获取最近登录时间()
        beijing_time = datetime.fromtimestamp(ret_time, tz=ZoneInfo("Asia/Shanghai"))
        # 转为常见的字符串格式（YYYY-MM-DD HH:MM:SS）
        self.ret = beijing_time.strftime("%Y-%m-%d %H:%M:%S")
        if self.ret is not None:
            self.boolean = True
            self.text = "获取最近最近登录时间成功 最近登录时间："
        else:
            self.boolean = False
            self.text = "获取最近最近登录时间失败，请检查代码，返回值："
        return self

    def 获取最大多开数(self):
        self.ret = HD登录_获取最大多开数()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取最大多开数成功 最大多开数："
        else:
            self.boolean = False
            self.text = "获取最大多开数失败，请检查代码，返回值："
        return self

    def 获取当前插件版本号(self):
        self.ret = HD登录_获取版本号()
        if self.ret > 0:
            self.boolean = True
            self.text = "获取版本号成功 当前插件版本号："
        else:
            self.boolean = False
            self.text = "获取版本号失败，请检查代码，返回值："
        return self
    def print(self):
        if self.login_ret:
            print(self.text + f"{self.ret}")
            return self.ret
        else:
            print(self.text + f"{self.ret}")
            return self.ret

    # def info(self):
    #     if self.login_ret:
    #         logger.info(self.text)
    #         return self.ret
    #     else:
    #         logger.error(self.text)
    #         return self.ret

    def debug(self):
        if self.login_ret:
            logger.debug(self.text + f" {self.ret}")
            return self.ret
        else:
            logger.error(self.text + f"{self.ret}")
            return self.ret