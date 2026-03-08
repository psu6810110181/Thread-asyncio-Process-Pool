# 🔢 Python Concurrency: Prime Number Finder

โปรแกรมหาจำนวนเฉพาะและจำลอง I/O tasks เพื่อแสดงการใช้งาน **asyncio**, **Threading**, และ **ProcessPoolExecutor** ใน Python

---

## 📌 วัตถุประสงค์

แสดงความแตกต่างและการใช้งานของ concurrency แบบต่าง ๆ ใน Python:

| วิธี | เหมาะกับ | หลักการ |
|------|----------|---------|
| `asyncio` | I/O-bound tasks (network, file) | Single-thread, cooperative multitasking |
| `threading` | I/O-bound tasks (blocking calls) | Multi-thread, แชร์ memory ร่วมกัน |
| `ProcessPoolExecutor` | CPU-bound tasks (คำนวณหนัก) | Multi-process, ข้าม Python GIL |

---

## 🚀 วิธีรันโปรแกรม

### ความต้องการของระบบ
- Python 3.8 ขึ้นไป
- ไม่ต้องติดตั้ง library เพิ่มเติม (ใช้ standard library ทั้งหมด)

### รันโปรแกรม
```bash
python main.py
```

---

## 🧩 โครงสร้างโปรแกรม

```
concurrent_python/
│
├── main.py       # โปรแกรมหลัก
└── README.md     # ไฟล์นี้
```

---

## 📖 อธิบายการทำงาน

### 1. 🔵 asyncio
```python
async def fetch_data(task_id, delay):
    await asyncio.sleep(delay)  # ไม่บล็อก event loop
    return f"ข้อมูลจาก Task {task_id}"

results = await asyncio.gather(*tasks)  # รัน 5 tasks พร้อมกัน
```
- ใช้ `async/await` จำลองการดึงข้อมูล (I/O)
- `asyncio.gather()` รัน tasks ทั้งหมดพร้อมกันใน single thread
- เหมาะกับงานที่ต้องรอ network/file โดยไม่เปลือง thread

### 2. 🟡 Threading
```python
def blocking_task(task_id, results, lock):
    time.sleep(0.5)  # blocking call
    with lock:
        results.append(result)

threads = [threading.Thread(target=blocking_task, ...) for i in range(5)]
```
- สร้าง 5 threads รันพร้อมกัน
- ใช้ `threading.Lock()` ป้องกัน race condition
- เหมาะกับ blocking I/O ที่ไม่รองรับ async

### 3. 🟢 ProcessPoolExecutor
```python
with ProcessPoolExecutor(max_workers=4) as executor:
    futures = [executor.submit(find_primes_in_range, s, e) for s, e in ranges]
```
- แบ่งช่วงตัวเลข 1–100,000 ออกเป็น 4 ส่วน
- แต่ละ process หาจำนวนเฉพาะในช่วงของตัวเอง
- ข้าม Python GIL ได้ → ใช้ CPU ได้หลาย core

---

## 📊 ผลลัพธ์ตัวอย่าง

```
╔══════════════════════════════════════════════════╗
║   Python Concurrency: asyncio + Thread + Process  ║
╚══════════════════════════════════════════════════╝

🔵 วิธีที่ 1: asyncio
  [asyncio] Task 1-5: เริ่มดึงข้อมูล...
  ⏱  ใช้เวลา: ~0.50 วินาที (5 tasks พร้อมกัน)

🟡 วิธีที่ 2: Threading
  [Thread] Thread 1-5: เริ่มทำงาน...
  ⏱  ใช้เวลา: ~0.50 วินาที (5 threads พร้อมกัน)

🟢 วิธีที่ 3: ProcessPool
  พบจำนวนเฉพาะ: 9,592 ตัว (จาก 1 ถึง 100,000)
  ⏱  ใช้เวลา: ~1-2 วินาที (4 processes พร้อมกัน)
```

---

## 💡 สรุปเมื่อใช้แบบไหน

- **asyncio** → เมื่อต้องการ concurrency สูงสุดสำหรับ I/O โดยใช้ resource น้อย
- **threading** → เมื่อใช้ library ที่ไม่รองรับ async หรือต้องการ blocking calls
- **ProcessPool** → เมื่อต้องการใช้ CPU หลาย core เช่น คำนวณ, image processing, ML

---

## 👨‍💻 เทคโนโลยีที่ใช้

- Python 3.8+
- `asyncio` (standard library)
- `threading` (standard library)
- `concurrent.futures.ProcessPoolExecutor` (standard library)
