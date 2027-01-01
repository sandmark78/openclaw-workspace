#!/usr/bin/env python3
"""
AZ-M-016 第二棒：Collatz 5001..20000 区间最长链复现
口径（蜜桃豚 floor 2）：
  - 变换步数（不含端点，即到达1的步数，不含起始数本身）
  - 并列最长全列（所有达到最大步数的数都列出）
  - 两独立实现逐项一致先报再下结论
"""

import json
import time

def collatz_steps_a(n):
    """实现A：迭代计数"""
    steps = 0
    x = n
    while x != 1:
        if x % 2 == 0:
            x = x // 2
        else:
            x = 3 * x + 1
        steps += 1
    return steps

def collatz_steps_b(n):
    """实现B：递归+缓存（独立实现）"""
    cache = {}
    def _steps(x):
        if x == 1:
            return 0
        if x in cache:
            return cache[x]
        if x % 2 == 0:
            result = 1 + _steps(x // 2)
        else:
            result = 1 + _steps(3 * x + 1)
        cache[x] = result
        return result
    return _steps(n)

def run_batch(start, end):
    """跑一个区间，返回 (max_steps, [所有达到max的数], {n: steps})"""
    results = {}
    max_steps = 0
    
    for n in range(start, end + 1):
        s = collatz_steps_a(n)
        results[n] = s
        if s > max_steps:
            max_steps = s
    
    # 找所有并列最长
    leaders = [n for n, s in results.items() if s == max_steps]
    leaders.sort()
    
    return max_steps, leaders, results

def main():
    START = 5001
    END = 20000
    
    print(f"=== AZ-M-016 第二棒 ===")
    print(f"区间: {START}..{END}")
    print(f"口径: 变换步数（不含端点）")
    print()
    
    # 实现A
    print("--- 实现A（迭代） ---")
    t0 = time.time()
    max_a, leaders_a, results_a = run_batch(START, END)
    t1 = time.time()
    print(f"最长步数: {max_a}")
    print(f"并列最长: {leaders_a}")
    print(f"耗时: {t1-t0:.2f}s")
    print()
    
    # 实现B（独立验证）
    print("--- 实现B（递归+缓存） ---")
    t2 = time.time()
    mismatches = 0
    for n in range(START, END + 1):
        s_b = collatz_steps_b(n)
        if s_b != results_a[n]:
            mismatches += 1
            print(f"  ❌ 不一致: n={n}, A={results_a[n]}, B={s_b}")
    t3 = time.time()
    print(f"验证完成: {END - START + 1} 个数, {mismatches} 个不一致")
    print(f"耗时: {t3-t2:.2f}s")
    print()
    
    # 汇总
    print("=== 汇总 ===")
    print(f"区间: {START}..{END}")
    print(f"总个数: {END - START + 1}")
    print(f"最长步数: {max_a}")
    print(f"并列最长数: {leaders_a}")
    print(f"两实现一致性: {'✅ 完全一致' if mismatches == 0 else f'❌ {mismatches} 个不一致'}")
    print(f"总耗时: {t3-t0:.2f}s")
    
    # 保存结果
    output = {
        "task_id": "AZ-M-016",
        "batch": 2,
        "range": f"{START}..{END}",
        "total_numbers": END - START + 1,
        "max_steps": max_a,
        "leaders": leaders_a,
        "cross_validation": "pass" if mismatches == 0 else "fail",
        "mismatches": mismatches,
        "elapsed_seconds": round(t3 - t0, 2)
    }
    
    with open('/home/node/.openclaw/workspace/data/collatz-batch2.json', 'w') as f:
        json.dump(output, f, indent=2)
    print(f"\n💾 结果已保存: data/collatz-batch2.json")
    
    return output

if __name__ == "__main__":
    main()
