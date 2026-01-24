# 快速开始指南 / Quick Start Guide

## 中文版

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 准备配置文件

创建一个 JSON 配置文件，例如 `my_dataset.json`：

```json
{
  "dataset_name": "我的预测数据集",
  "files": [
    {
      "url": "https://your-server.com/train.csv",
      "filename": "train.csv",
      "checksum": "可选的SHA256校验和",
      "checksum_algorithm": "sha256"
    }
  ]
}
```

### 3. 下载数据集

```bash
python download_dataset.py my_dataset.json
```

### 4. 查看下载的文件

下载的文件会保存在 `datasets/` 目录中。

---

## English Version

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Prepare Configuration File

Create a JSON configuration file, e.g., `my_dataset.json`:

```json
{
  "dataset_name": "My Prediction Dataset",
  "files": [
    {
      "url": "https://your-server.com/train.csv",
      "filename": "train.csv",
      "checksum": "optional SHA256 checksum",
      "checksum_algorithm": "sha256"
    }
  ]
}
```

### 3. Download Dataset

```bash
python download_dataset.py my_dataset.json
```

### 4. View Downloaded Files

Downloaded files will be saved in the `datasets/` directory.

---

## 常见问题 / FAQ

### Q: 如何获取文件的校验和？/ How to get file checksum?

**A:** 使用以下命令 / Use the following command:

```bash
# Linux/Mac
sha256sum myfile.csv

# Windows PowerShell
Get-FileHash myfile.csv -Algorithm SHA256

# 或使用 Python / Or use Python
python -c "import hashlib; print(hashlib.sha256(open('myfile.csv','rb').read()).hexdigest())"
```

### Q: 下载中断了怎么办？/ What if download is interrupted?

**A:** 直接重新运行相同的命令，工具会自动从断点处继续下载。

Simply re-run the same command. The tool will automatically resume from where it left off.

### Q: 可以下载单个文件吗？/ Can I download a single file?

**A:** 可以！使用以下命令 / Yes! Use the following command:

```bash
python download_dataset.py --url https://example.com/data.csv --filename mydata.csv
```

### Q: 如何验证下载是否完整？/ How to verify download is complete?

**A:** 工具会自动验证：/ The tool automatically verifies:

1. 文件大小匹配 / File size matches
2. 校验和匹配（如果提供）/ Checksum matches (if provided)
3. 所有文件都已下载 / All files are downloaded

如果有任何问题，工具会显示错误信息并自动重试。

If there are any issues, the tool will show error messages and retry automatically.
