# Changelog / 更新日志

All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-01-24

### Added / 新增

#### Core Features / 核心功能
- Complete dataset downloader with integrity verification / 具有完整性验证的数据集下载器
- Automatic retry mechanism with exponential backoff / 带指数退避的自动重试机制
- Resume capability for interrupted downloads / 中断下载的断点续传功能
- Checksum verification (SHA256, SHA1, MD5, etc.) / 校验和验证（SHA256、SHA1、MD5等）
- Real-time progress tracking with tqdm / 使用tqdm实时显示进度
- Multi-file dataset support via JSON configuration / 通过JSON配置支持多文件数据集
- Configurable retry attempts and chunk sizes / 可配置的重试次数和分块大小

#### Files / 文件
- `download_dataset.py` - Main downloader script / 主下载器脚本
  - DatasetDownloader class with complete functionality / 具有完整功能的DatasetDownloader类
  - Command-line interface with argparse / 带argparse的命令行界面
  - Comprehensive error handling / 全面的错误处理
  
- `requirements.txt` - Python dependencies / Python依赖
  - requests >= 2.31.0
  - tqdm >= 4.66.0
  
- `README.md` - Comprehensive documentation / 完整文档
  - Bilingual (Chinese/English) / 双语（中文/英文）
  - Feature list / 功能列表
  - Usage examples / 使用示例
  - Troubleshooting guide / 故障排除指南
  
- `QUICKSTART.md` - Quick start guide / 快速开始指南
  - Step-by-step instructions / 分步说明
  - FAQ section / 常见问题解答
  
- `example_config.json` - Sample configuration file / 示例配置文件
  - Template for dataset configuration / 数据集配置模板
  
- `test_download.py` - Test suite / 测试套件
  - Checksum calculation tests / 校验和计算测试
  - Configuration structure tests / 配置结构测试
  - File download and verification tests / 文件下载和验证测试
  
- `usage_examples.py` - Usage examples / 使用示例
  - Single file download examples / 单文件下载示例
  - Multi-file dataset examples / 多文件数据集示例
  - Checksum calculation examples / 校验和计算示例
  
- `.gitignore` - Git ignore rules / Git忽略规则
  - Excludes downloaded datasets / 排除已下载的数据集
  - Excludes Python cache / 排除Python缓存
  - Excludes temporary files / 排除临时文件

### Security / 安全
- CodeQL analysis passed with 0 vulnerabilities / CodeQL分析通过，0个漏洞
- Input validation for URLs and file paths / URL和文件路径的输入验证
- Secure file handling / 安全的文件处理
- SSL certificate verification by default / 默认启用SSL证书验证

### Quality / 质量
- All tests passing (3/3) / 所有测试通过（3/3）
- Code review completed and issues resolved / 代码审查完成并解决了问题
- Comprehensive error handling / 全面的错误处理
- Clean code with type hints / 带类型提示的整洁代码

### Documentation / 文档
- Bilingual README (Chinese/English) / 双语README（中文/英文）
- Quick start guide / 快速开始指南
- Usage examples / 使用示例
- API documentation in docstrings / 文档字符串中的API文档

---

## Purpose / 目的

This tool was created to solve the problem: "我需要下载完整的预测数据集，不要有缺失部分"
(I need to download the complete prediction dataset, without any missing parts)

此工具旨在解决以下问题："我需要下载完整的预测数据集，不要有缺失部分"

The solution ensures:
- No missing parts through retry logic / 通过重试逻辑确保没有缺失部分
- Data integrity through checksum verification / 通过校验和验证确保数据完整性
- Resumability for large downloads / 大文件下载的可恢复性
- Complete dataset download verification / 完整数据集下载验证
