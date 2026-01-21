# 代码改动总结 (AMSS-NCKU Performance Optimization)

本次修改主要致力于性能分析工具的集成以及 `TwoPuncture` 初始数据生成模块的并行化优化。

## 1. 新增文件

### `performance_analyzer.py`
这是一个全新的性能分析模块，用于监控程序各阶段的运行时间及内存占用。
*   **功能**: 提供 `start_stage`, `end_stage`, `print_report` 接口。
*   **输出**: 自动生成 `performance_report.txt` (可读文本) 和 `performance_data.json` (结构化数据)。

## 2. 修改文件

### `AMSS_NCKU_source/makefile.inc`
**目的**: 启用 OpenMP 并行编译与调试符号。
```makefile
# 在 LDLIBS 中添加了 -fopenmp
LDLIBS = ... -fopenmp

# 在 CXXAPPFLAGS 中添加了 -fopenmp 和 -g
CXXAPPFLAGS  = -O3 -g -fopenmp ...
```

### `makefile_and_run.py`
**目的**: 在运行时显式指定并行线程数。
*   **位置**: `run_TwoPunctureABE` 函数
*   **改动**:
    ```python
    # 原代码 (可能为单线程或默认)
    # TwoPuncture_command = "./TwoPunctureABE"

    # 新代码 (强制 16 线程并行)
    TwoPuncture_command = "export OMP_NUM_THREADS=16 && ./TwoPunctureABE"
    ```

### `AMSS_NCKU_Program.py`
**目的**: 集成性能分析探针。
*   **改动**:
    1.  `import performance_analyzer`
    2.  在以下阶段前后添加了 `perf_analyzer.start_stage()` 和 `perf_analyzer.end_stage()`:
        *   Initialization (初始化)
        *   Code Generation (代码生成)
        *   Compilation (编译)
        *   Initial Data Generation (TwoPuncture 数据生成)
        *   Main Simulation (主模拟)
        *   Post-Processing & Visualization (后处理)
    3.  程序结束时调用 `perf_analyzer.print_report()` 和 `perf_analyzer.save_report()`。

### `plot_GW_strain_amplitude_xiaoqu.py`
**目的**: 修复潜在的路径拼接 Bug。
*   **改动**: 使用 `os.path.join` 替代硬编码的字符串拼接，提高跨平台兼容性。

## 3. 性能分析操作指南 (Reproduce Performance Analysis)

如果您需要再次进行性能热点分析，请使用以下步骤（避免单线程运行导致的误判）：

```bash
# 1. 进入输出目录
cd ~/AMSS-NCKU/GW150914/AMSS_NCKU_output

# 2. 使用 perf 运行 (关键是加上 OMP_NUM_THREADS)
OMP_NUM_THREADS=16 perf record -g ./TwoPunctureABE

# 3. 查看前 10 个耗时函数
perf report --header --sort=dso,symbol --stdio --no-children | grep -v "^#" | head -n 20
```
