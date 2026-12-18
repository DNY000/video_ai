r"""Giữ Windows không tự ngủ khi đang chạy job dài (Colab/Kaggle/render). Không đổi cài đặt nguồn;
hết tác dụng ngay khi tiến trình này thoát (Ctrl+C hoặc kill PID).

    .venv\Scripts\python.exe tools\keep_awake.py
"""
import ctypes
import time

ES_CONTINUOUS, ES_SYSTEM_REQUIRED = 0x80000000, 0x00000001
ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
print("keep-awake on (màn hình vẫn có thể tắt)", flush=True)
try:
    while True:
        time.sleep(30)
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
finally:
    ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
