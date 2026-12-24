# 英文版复验

从项目根执行，先解压 taskflow 分支的英文读者 ZIP 并把 REPO 指向解压后的根目录。核实版本 f8063674105b02995433092089c9320b1276aa26。使用 Python 3.12.12。只对已审查的代码副本执行下列命令。

```sh
b=books/edualc/taskflow-en
python3.12 "$b/lab/check_pilot.py" "$REPO"
python3.12 "$b/lab/replay_offline.py" "$REPO"
node books/tools/src/cli.ts check "$b" --lang en --release
python3.12 "$b/lab/check_delivery.py"
```

复建会变更文件摘要。需重新校验并记录验收版本。试读使用专门脚本，在三章前加入全书目录和跳读指引。

```sh
node books/tools/src/cli.ts build "$b" --lang en --out "$b/delivery/edualc-volume-1-en.pdf"
node books/tools/src/cli.ts build "$b" --lang en --format epub --out "$b/delivery/edualc-volume-1-en.epub"
python3.12 "$b/lab/preview_en.py"
```

脚本核对实录片段、入口源码和成品命令文本。命令文本比对不等于跨平台实跑。历史联网记录及用量保留在中文原稿的 lab 下，英文改写使用同一批实录。
