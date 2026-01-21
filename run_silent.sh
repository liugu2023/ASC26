#!/bin/bash

# 静默运行主程序（不在终端显示输出，仅保存到文件）
# 使用方法: ./run_silent.sh
clear
rm -rf ./GW150914
echo "清理旧数据完成。"
# 设置输出目录
LOG_DIR="./logs"
mkdir -p "$LOG_DIR"

# 生成带时间戳的日志文件名
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
LOG_FILE="$LOG_DIR/output_${TIMESTAMP}.log"

echo "开始运行 AMSS_NCKU_Program.py（后台模式）"
echo "输出将保存到: $LOG_FILE"

# 运行主程序，将所有输出重定向到日志文件（不显示在终端）
/home/localhost/miniconda3/envs/asc26/bin/python AMSS_NCKU_Program.py > "$LOG_FILE" 2>&1

# 检查程序退出状态
EXIT_CODE=$?

if [ $EXIT_CODE -eq 0 ]; then
    echo "程序执行成功！日志已保存到: $LOG_FILE"
else
    echo "程序执行失败（退出代码: $EXIT_CODE）"
    echo "请查看日志文件: $LOG_FILE"
fi

exit $EXIT_CODE
