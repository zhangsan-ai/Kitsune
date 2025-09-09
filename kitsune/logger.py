import loguru
import os
import inspect
import sys
from typing import Optional
from functools import wraps


class LoggerManager:
    """
    日志管理器类
    提供更优雅和高效的日志管理方式
    """
    _instance = None
    _initialized = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        # 确保只初始化一次
        if not self._initialized:
            self._loggers = {}
            self._configured_files = set()
            self._initialized = True
    
    @staticmethod
    def _get_project_root() -> str:
        """获取项目根目录，通过多级策略定位"""
        # 策略1：通过调用栈定位用户项目根目录
        try:
            for frame in inspect.stack():
                frame_file = frame.filename
                if "logger.py" not in frame_file:
                    return os.path.dirname(os.path.abspath(frame_file))
        except (IndexError, OSError):
            pass

        # 策略2：使用用户执行的脚本所在目录
        try:
            user_script = os.path.abspath(sys.argv[0])
            return os.path.dirname(user_script)
        except (IndexError, OSError):
            pass

        # 策略3：使用当前工作目录
        return os.getcwd()
    
    def _get_log_directory(self, user_log_dir: Optional[str] = None) -> str:
        """获取日志目录，处理权限问题并提供兜底方案"""
        if user_log_dir:
            log_dir = user_log_dir
        else:
            project_root = self._get_project_root()
            log_dir = os.path.join(project_root, "kitsune_logs")

        # 尝试创建目录，处理权限问题
        try:
            os.makedirs(log_dir, exist_ok=True)
            return log_dir
        except PermissionError:
            # 权限不足时使用系统临时目录
            temp_dir = os.environ.get("TEMP", "/tmp")
            log_dir = os.path.join(temp_dir, "kitsune_logs")
            os.makedirs(log_dir, exist_ok=True)
            return log_dir
        except OSError as e:
            # 处理其他可能的目录创建错误
            raise RuntimeError(f"无法创建日志目录: {str(e)}") from e
    
    def get_logger(self, name: str = "kitsune", user_log_dir: Optional[str] = None) -> "loguru.Logger":
        """
        获取指定名称的日志记录器
        
        Args:
            name: 日志记录器名称
            user_log_dir: 用户指定的日志目录
            
        Returns:
            loguru.Logger: 日志记录器实例
        """
        if name in self._loggers:
            return self._loggers[name]
        
        # 获取日志目录和文件路径
        log_dir = self._get_log_directory(user_log_dir)
        log_file = os.path.join(log_dir, f"{name}.log")
        
        # 创建新的日志记录器
        logger_instance = loguru.logger.bind(name=name)
        
        # 仅在日志文件未添加时添加
        if log_file not in self._configured_files:
            logger_instance.add(
                sink=log_file,
                level="DEBUG",
                format="{time:YYYY-MM-DD HH:mm:ss}| {level}|{name}|{message}",
                encoding="utf-8",
                rotation="100 MB",
                retention="7 days"
            )
            self._configured_files.add(log_file)
            # 移除了日志文件路径记录，避免写入日志文件中
        
        self._loggers[name] = logger_instance
        return logger_instance


# 创建全局日志管理器实例
logger_manager = LoggerManager()

# 获取默认日志记录器
logger = logger_manager.get_logger()


def with_logger(logger_name: str = None):
    """
    装饰器：为函数自动添加日志记录器
    
    Args:
        logger_name: 日志记录器名称，如果为None则使用函数模块名
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 获取函数的模块名作为日志记录器名称
            name = logger_name or func.__module__ or "unknown"
            func_logger = logger_manager.get_logger(name)
            
            # 添加日志记录器到函数参数中
            kwargs['logger'] = func_logger
            
            # 记录函数调用
            func_logger.debug(f"调用函数 {func.__name__}，参数: args={args}, kwargs={kwargs}")
            
            try:
                result = func(*args, **kwargs)
                func_logger.debug(f"函数 {func.__name__} 执行成功")
                return result
            except Exception as e:
                func_logger.error(f"函数 {func.__name__} 执行失败: {str(e)}", exc_info=True)
                raise
        return wrapper
    return decorator