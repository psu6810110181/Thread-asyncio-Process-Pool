"""
ระบบหาจำนวนเฉพาะ (Prime Number Finder)
แสดงการใช้งาน asyncio, threading, และ process pool
"""

import asyncio
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from typing import List


def is_prime(n: int) -> bool:
    """ตรวจสอบว่าตัวเลขเป็นจำนวนเฉพาะหรือไม่"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def find_primes_in_range(start: int, end: int) -> List[int]:
    """หาจำนวนเฉพาะในช่วงที่กำหนด (ใช้กับ Process Pool)"""
    primes = [n for n in range(start, end) if is_prime(n)]
    print(f"  [Process] ช่วง {start}-{end}: พบ {len(primes)} จำนวนเฉพาะ")
    return primes


async def fetch_data(task_id: int, delay: float) -> str:
    """จำลองการดึงข้อมูลแบบ async (I/O-bound)"""
    print(f"  [asyncio] Task {task_id}: เริ่มดึงข้อมูล...")
    await asyncio.sleep(delay)  # จำลอง network delay
    result = f"ข้อมูลจาก Task {task_id}"
    print(f"  [asyncio] Task {task_id}: ดึงข้อมูลสำเร็จ ✓")
    return result


async def run_asyncio_demo():
    """รัน asyncio tasks พร้อมกัน"""
    print("\n" + "="*50)
    print("🔵 วิธีที่ 1: asyncio (สำหรับ I/O-bound tasks)")
    print("="*50)

    start = time.perf_counter()

    # รัน 5 tasks พร้อมกันด้วย asyncio
    tasks = [fetch_data(i, delay=0.5) for i in range(1, 6)]
    results = await asyncio.gather(*tasks)

    elapsed = time.perf_counter() - start
    print(f"\n  ผลลัพธ์: {results}")
    print(f"  ⏱  ใช้เวลา: {elapsed:.2f} วินาที (รัน 5 tasks พร้อมกัน)")




def blocking_task(task_id: int, results: list, lock: threading.Lock):
    """จำลองงานที่ต้องรอ (blocking I/O)"""
    print(f"  [Thread] Thread-{task_id}: เริ่มทำงาน...")
    time.sleep(0.5)  # จำลอง blocking I/O
    result = f"ผลลัพธ์จาก Thread-{task_id}"
    with lock:
        results.append(result)
    print(f"  [Thread] Thread-{task_id}: เสร็จแล้ว ✓")


def run_threading_demo():
    """รัน threading demo"""
    print("\n" + "="*50)
    print("🟡 วิธีที่ 2: Threading (สำหรับ I/O-bound tasks)")
    print("="*50)

    start = time.perf_counter()
    results = []
    lock = threading.Lock()

    # สร้างและรัน 5 threads พร้อมกัน
    threads = []
    for i in range(1, 6):
        t = threading.Thread(target=blocking_task, args=(i, results, lock))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    elapsed = time.perf_counter() - start
    print(f"\n  ผลลัพธ์: {results}")
    print(f"  ⏱  ใช้เวลา: {elapsed:.2f} วินาที (รัน 5 threads พร้อมกัน)")




def run_process_pool_demo():
    """รัน Process Pool demo สำหรับ CPU-intensive tasks"""
    print("\n" + "="*50)
    print("🟢 วิธีที่ 3: ProcessPoolExecutor (สำหรับ CPU-bound tasks)")
    print("="*50)

    # แบ่งช่วงตัวเลขออกเป็น 4 ส่วน
    ranges = [(1, 25000), (25000, 50000), (50000, 75000), (75000, 100000)]

    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(find_primes_in_range, s, e) for s, e in ranges]
        all_primes = []
        for future in futures:
            all_primes.extend(future.result())

    all_primes.sort()
    elapsed = time.perf_counter() - start

    print(f"\n  พบจำนวนเฉพาะทั้งหมด: {len(all_primes)} ตัว (จาก 1 ถึง 100,000)")
    print(f"  10 ตัวแรก: {all_primes[:10]}")
    print(f"  10 ตัวสุดท้าย: {all_primes[-10:]}")
    print(f"  ⏱  ใช้เวลา: {elapsed:.2f} วินาที (รัน 4 processes พร้อมกัน)")






async def main():
    print("╔══════════════════════════════════════════════════╗")
    print("║   Python Concurrency: asyncio + Thread + Process  ║")
    print("║   โปรแกรมหาจำนวนเฉพาะและจำลอง I/O tasks          ║")
    print("╚══════════════════════════════════════════════════╝")

    # 1. asyncio demo
    await run_asyncio_demo()

    # 2. threading demo
    run_threading_demo()

    # 3. process pool demo
    run_process_pool_demo()

    print("\n" + "="*50)
    print("✅ เสร็จสิ้น! สรุปการใช้งาน:")
    print("  - asyncio    → เหมาะกับ I/O-bound (network, file) แบบ single-thread")
    print("  - threading  → เหมาะกับ I/O-bound ที่ต้องการ blocking calls")
    print("  - ProcessPool → เหมาะกับ CPU-bound (คำนวณหนัก) ข้าม GIL ได้")
    print("="*50)


if __name__ == "__main__":
    asyncio.run(main())