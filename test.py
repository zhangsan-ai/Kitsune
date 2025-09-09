from kitsune import *

Login().set_dll_path("./lib/HDDebug64.dll")
Login().login("zhangsan","").debug()
Login().get_point().debug()
Login().get_timestamp().debug()
Login().get_times().debug()
Login().get_open_max().debug()
Login().get_version().debug()

登录模块().登录插件("","")