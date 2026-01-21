import time
import json
import os
import datetime

class PerformanceAnalyzer:
    def __init__(self):
        self.stages = {}
        self.current_stages = {}
        self.start_time = time.time()

    def start_stage(self, stage_name):
        """Start recording time for a specific stage."""
        print(f" [性能分析] 开始阶段: {stage_name} ...")
        self.current_stages[stage_name] = time.time()

    def end_stage(self, stage_name):
        """Stop recording time for a specific stage."""
        if stage_name in self.current_stages:
            start_time = self.current_stages.pop(stage_name)
            elapsed = time.time() - start_time
            self.stages[stage_name] = elapsed
            print(f" [性能分析] 完成阶段: {stage_name} (耗时: {elapsed:.4f} 秒)")
        else:
            print(f" [性能分析] 警告: 阶段 '{stage_name}' 结束但从未开始。")

    def print_report(self):
        """Print a summary report to stdout."""
        print("\n" + "="*70)
        print(" 性能分析报告")
        print("="*70)
        print(f" {'阶段名称':<40} | {'耗时 (秒)':<15}")
        print("-" * 70)
        total_recorded = 0
        for name, duration in self.stages.items():
            print(f" {name:<40} | {duration:<15.4f}")
            total_recorded += duration
        print("-" * 70)
        print(f" {'总计时间':<40} | {total_recorded:<15.4f}")
        print("="*70 + "\n")

    def save_report(self, output_dir="."):
        """Save the report to text and JSON files with timestamps."""
        # Ensure output directory exists
        if not os.path.exists(output_dir):
            try:
                os.makedirs(output_dir)
            except OSError:
                pass

        # Generate timestamp for the filename
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

        # Save text report
        txt_filename = f"performance_report_{timestamp}.txt"
        txt_path = os.path.join(output_dir, txt_filename)
        try:
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write(f"性能分析报告\n")
                f.write(f"生成时间: {datetime.datetime.now()}\n")
                f.write("="*70 + "\n")
                f.write(f"{'阶段名称':<40} | {'耗时 (秒)':<15}\n")
                f.write("-" * 70 + "\n")
                total_recorded = 0
                for name, duration in self.stages.items():
                    f.write(f"{name:<40} | {duration:.4f}\n")
                    total_recorded += duration
                f.write("-" * 70 + "\n")
                f.write(f"{'总计时间':<40} | {total_recorded:.4f}\n")
            print(f" [性能分析] 报告已保存到 {txt_path}")
        except Exception as e:
            print(f" [性能分析] 保存文本报告失败: {e}")

        # Save JSON data
        json_filename = f"performance_data_{timestamp}.json"
        json_path = os.path.join(output_dir, json_filename)
        try:
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(self.stages, f, indent=4, ensure_ascii=False)
            print(f" [性能分析] JSON 数据已保存到 {json_path}")
        except Exception as e:
            print(f" [性能分析] 保存 JSON 报告失败: {e}")

# Global instance
perf_analyzer = PerformanceAnalyzer()
