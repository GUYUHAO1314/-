# 完整预测数据集下载工具 / Complete Prediction Dataset Downloader

这是一个可靠的数据集下载工具，确保预测数据集完整下载，不会有缺失部分。

A reliable dataset downloader that ensures complete download of prediction datasets without any missing parts.

## 功能特点 / Features

- ✅ **自动重试** / Automatic retry on failure
- ✅ **断点续传** / Resume interrupted downloads
- ✅ **完整性验证** / Checksum verification for data integrity
- ✅ **进度跟踪** / Real-time progress tracking
- ✅ **多文件支持** / Multi-file dataset support
- ✅ **详细日志** / Comprehensive logging
- ✅ **错误处理** / Robust error handling

## 安装 / Installation

```bash
# 安装依赖 / Install dependencies
pip install -r requirements.txt
```

## 使用方法 / Usage

### 方法 1: 使用配置文件下载完整数据集 / Method 1: Download complete dataset from config file

1. 创建配置文件 (JSON格式) / Create a configuration file (JSON format):

```json
{
  "dataset_name": "My Prediction Dataset",
  "files": [
    {
      "url": "https://example.com/train.csv",
      "filename": "train.csv",
      "checksum": "abc123...",
      "checksum_algorithm": "sha256"
    },
    {
      "url": "https://example.com/test.csv",
      "filename": "test.csv",
      "checksum": "def456...",
      "checksum_algorithm": "sha256"
    }
  ]
}
```

2. 运行下载器 / Run the downloader:

```bash
python download_dataset.py my_dataset_config.json
```

### 方法 2: 下载单个文件 / Method 2: Download single file

```bash
# 带校验和验证 / With checksum verification
python download_dataset.py --url https://example.com/data.csv \
                          --checksum abc123... \
                          --algorithm sha256

# 不带校验和 / Without checksum
python download_dataset.py --url https://example.com/data.csv \
                          --filename my_data.csv
```

### 高级选项 / Advanced Options

```bash
# 指定输出目录 / Specify output directory
python download_dataset.py config.json --output ./my_datasets

# 设置最大重试次数 / Set maximum retry attempts
python download_dataset.py config.json --retries 10

# 禁用 SSL 验证 (不推荐) / Disable SSL verification (not recommended)
python download_dataset.py config.json --no-verify-ssl
```

## 配置文件格式 / Configuration File Format

配置文件是一个 JSON 文件，包含以下字段：

The configuration file is a JSON file with the following fields:

```json
{
  "dataset_name": "数据集名称 / Dataset name",
  "description": "数据集描述 (可选) / Dataset description (optional)",
  "files": [
    {
      "url": "文件 URL / File URL",
      "filename": "保存的文件名 / Saved filename",
      "checksum": "预期的校验和 (可选) / Expected checksum (optional)",
      "checksum_algorithm": "校验和算法 (默认: sha256) / Checksum algorithm (default: sha256)",
      "description": "文件描述 (可选) / File description (optional)"
    }
  ]
}
```

## 关键功能说明 / Key Features Explained

### 1. 断点续传 / Resume Capability

如果下载中断，工具会自动从断点处继续下载，避免重复下载已完成的部分。

If a download is interrupted, the tool automatically resumes from where it left off, avoiding re-downloading completed portions.

### 2. 完整性验证 / Integrity Verification

使用校验和 (checksum) 确保下载的文件完整且未损坏：

Use checksums to ensure downloaded files are complete and uncorrupted:

- 支持多种算法 / Supports multiple algorithms: SHA256, SHA1, MD5
- 自动验证文件大小 / Automatic file size verification
- 校验和不匹配时自动重新下载 / Automatic re-download on checksum mismatch

### 3. 自动重试机制 / Automatic Retry Mechanism

- 默认最多重试 5 次 / Default maximum of 5 retry attempts
- 指数退避策略 / Exponential backoff strategy
- 智能错误处理 / Intelligent error handling

### 4. 进度跟踪 / Progress Tracking

实时显示下载进度，包括：

Real-time download progress display including:
- 当前速度 / Current speed
- 已下载大小 / Downloaded size
- 预计剩余时间 / Estimated time remaining

## 示例 / Examples

查看 `example_config.json` 文件了解配置示例。

See `example_config.json` for a configuration example.

## 故障排除 / Troubleshooting

### 问题: 下载失败 / Issue: Download fails

**解决方案 / Solution:**
1. 检查网络连接 / Check network connection
2. 验证 URL 是否正确 / Verify URL is correct
3. 增加重试次数 `--retries 10` / Increase retry attempts with `--retries 10`
4. 检查磁盘空间 / Check disk space

### 问题: 校验和不匹配 / Issue: Checksum mismatch

**解决方案 / Solution:**
1. 确认配置文件中的校验和正确 / Confirm checksum in config is correct
2. 删除现有文件重新下载 / Delete existing file and re-download
3. 检查文件是否在传输中损坏 / Check if file was corrupted during transfer

### 问题: 断点续传不工作 / Issue: Resume not working

**解决方案 / Solution:**
1. 确保服务器支持 Range 请求 / Ensure server supports Range requests
2. 删除 `.tmp` 文件重新下载 / Delete `.tmp` files and re-download

## 技术细节 / Technical Details

- **语言 / Language:** Python 3.7+
- **主要依赖 / Main dependencies:** 
  - `requests`: HTTP 请求 / HTTP requests
  - `tqdm`: 进度条显示 / Progress bar display
- **支持的校验和算法 / Supported checksum algorithms:** MD5, SHA1, SHA256, SHA512

## 贡献 / Contributing

欢迎提交问题和拉取请求！

Issues and pull requests are welcome!

## 许可证 / License

MIT License

---

**注意 / Note:** 确保您有权限下载目标数据集，并遵守相关的使用条款和条件。

Make sure you have permission to download the target datasets and comply with relevant terms and conditions.