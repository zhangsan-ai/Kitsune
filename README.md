# Kitsune

一个支持中英文函数名和类名的Python库，提供多语言编程体验。

## 项目介绍

Kitsune是一个创新的Python库，允许开发者使用中文或英文函数名和类名进行编程。通过简单的语言设置，用户可以在不同语言之间无缝切换，享受更加灵活的编程体验。

## 功能特点

- 支持中英文函数名和类名
- 全局语言设置功能
- 模块化设计，易于扩展
- 多文件组织结构，便于管理大量函数和类
- 完善的日志系统

## 安装说明

```bash
# 克隆项目
git clone <repository-url>

# 安装依赖
pip install -r requirements.txt
```

## 使用方法

```python
import kitsune as ks

# 设置语言环境
ks.set_language('zh')  # 中文模式
# 或
ks.set_language('en')  # 英文模式

# 获取并使用函数
func = ks.get_object('函数名')
result = func(param1, param2)
```

## 项目结构

```
kitsune/
├── kitsune/                # 核心代码目录
│   ├── __init__.py         # 包初始化文件
│   ├── final_multilang.py  # 多语言支持核心模块
│   ├── math_utils.py       # 数学工具模块
│   ├── user.py             # 用户相关模块
│   ├── data.py             # 数据处理模块
│   └── ...                 # 更多功能模块
├── demo.py                 # 演示程序
├── demo_multi_files.py     # 多文件组织演示
└── README.md               # 说明文档
```

## 依赖项

- Python 3.6+
- loguru (日志库)
- tzdata (时区数据，Windows系统必需)

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request来改进这个项目。