# ECDICT for macOS Dictionary

将 ECDICT 简明英汉增强版转换为 macOS「词典」可用的格式，支持系统查词弹窗。

## 词库下载与来源

**[下载增强版词库 · StarDict ZIP（约 70 MB）](https://github.com/skywind3000/ECDICT/releases/download/1.0.28/ecdict-stardict-28.zip)**

词库由 [skywind3000/ECDICT](https://github.com/skywind3000/ECDICT) 发布，取自 [1.0.28 版](https://github.com/skywind3000/ECDICT/releases/tag/1.0.28) 的带音标纯文本包，共 3,402,564 条记录。可查阅上游的[选词来源](https://github.com/skywind3000/ECDICT/wiki/选词)和[项目许可证](https://github.com/skywind3000/ECDICT/blob/master/LICENSE)。

本仓库只提供转换工具和排版源码。ZIP 是构建输入，不能直接拖入 macOS「词典」。下方命令会自动下载并校验文件。若已手动下载，请把 `ecdict-stardict-28.zip` 放在仓库根目录，跳过 `curl` 那一行。

## 显示效果

- 单词和音标同行，音标与词性用灰色显示，中文释义缩进。
- 将常见的 `n.`、`a.`、`vt.` 等缩写展开为英文词性，保留专业领域标签。
- 系统查词弹窗使用紧凑布局，隐藏识别出的考试和词频标记。
- 只使用词库提供的音标和释义。遇到不认识的行格式时保留原文。

## 构建和安装

需要 macOS、Python 3、系统自带的 xsltproc 和 Apple Dictionary Development Kit。可从 [Apple Developer Downloads](https://developer.apple.com/download/all/) 获取包含该工具的 Additional Tools for Xcode。将下方的 KIT 改为本机工具目录。

在仓库根目录运行。构建脚本会重建 `objects/`，请先移走其中需要保留的文件。完整构建需要数 GB 临时空间。

```sh
KIT="/path/to/Dictionary Development Kit"
curl -fL https://github.com/skywind3000/ECDICT/releases/download/1.0.28/ecdict-stardict-28.zip -o ecdict-stardict-28.zip
echo 'c707d0f3ded6ec79b96466da4a1574e074703da5af9c120fbad97f9cb08c6f2c  ecdict-stardict-28.zip' | shasum -a 256 -c - &&
python3 convert.py ecdict-stardict-28.zip > ECDICT.xml &&
  bash "$KIT/bin/build_dict.sh" -s 0 ECDICT ECDICT.xml DefaultStyle.css Info.plist
```

退出「词典」，在 Finder 中按 ⇧⌘G 前往 `~/Library/Dictionaries/`，将 `objects/ECDICT.dictionary` 复制进去。已有同名词典时请先将旧版移到其他目录备份。重新打开「词典」，在设置中勾选 ECDICT。

确认查词正常后，可删除仓库中的 XML、下载包和构建目录。安装后的词典可离线使用。

## 调整与测试

`OtherResources/Entry.xsl` 在显示时识别音标、词性和释义，`DefaultStyle.css` 控制字体、颜色和间距。对本项目生成的词典，修改样式后只需替换已安装包 Contents 下的同名文件，重新打开词典。系统查词弹窗可能仍缓存旧样式。

运行 `python3 test.py > /dev/null` 检查合成样例的转换、字符转义和排版。测试不需要下载词库。转换器仅针对上述版本的纯文本 StarDict 包，Apple 构建工具可能跳过过长的索引键。
