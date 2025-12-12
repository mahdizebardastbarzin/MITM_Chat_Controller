# victim_a.py
# کلاس VictimA که برای شبیه‌سازی پیام‌رسانی طرف A استفاده می‌شود.
# این فایل وابستگی بیرونی ندارد و با ماژول‌های استاندارد پایتون (tkinter, threading, queue) کار می‌کند.

import threading
import queue
import time

# الگوریتم سادهٔ رمزنگاری آموزشی: XOR با کلید بایت‌-محور
# (توضیحات فنی برای استفادهٔ آموزشی و شبیه‌سازی) 

def xor_encrypt(data: bytes, key: bytes) -> bytes:
    """ Encrypt/decrypt using repeating-key XOR. """
    return bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])

class VictimA:
    """کلاس شبیه‌ساز قربانی A.
    - وظیفهٔ تولید پیام‌های متنی است.
    - پیام‌ها را رمزگذاری (XOR) می‌کند و به صف خروجی می‌فرستد.
    - می‌تواند پیام‌های دریافتی را از صف ورودی خوانده و نمایش دهد.
    """

    def __init__(self, out_queue: queue.Queue, in_queue: queue.Queue, key: bytes = b"secret"):
        self.out_queue = out_queue      # صفی که پیام‌های رمزنگاری‌شده را برای MITM می‌فرستد
        self.in_queue = in_queue        # صفی که پیام‌های دریافتی رمزنگاری‌شده از MITM در آن قرار می‌گیرد
        self.key = key
        self.running = False

    def send_text(self, text: str):
        """متن را می‌گیرد، به بایت تبدیل می‌کند، رمزنگاری می‌کند و به صف خروجی می‌فرستد."""
        raw = text.encode("utf-8")
        cipher = xor_encrypt(raw, self.key)
        # ارسال یک تاپل شاملِ نوع پیام و دادهٔ رمزنگاری شده
        self.out_queue.put(("A->B", cipher))

    def _process_incoming_loop(self, on_receive):
        """لوپ پس‌زمینه برای خواندن پیام‌های ورودی و فراخوانی callback برای نمایش."""
        while self.running:
            try:
                tag, data = self.in_queue.get(timeout=0.2)
            except queue.Empty:
                continue
            # انتظار می‌رود داده‌ها رمزنگاری شده باشند؛ این کلاس صرفاً نمایش‌دهنده است
            try:
                plaintext = xor_encrypt(data, self.key).decode("utf-8")
            except Exception:
                plaintext = "[خطا در رمزگشایی]"
            on_receive(tag, data, plaintext)

    def start(self, on_receive):
        """شروع کردن لوپ دریافت در یک ترد جداگانه. on_receive(tag, raw_bytes, plaintext) فراخوانی می‌شود."""
        if self.running:
            return
        self.running = True
        self._thread = threading.Thread(target=self._process_incoming_loop, args=(on_receive,), daemon=True)
        self._thread.start()

    def stop(self):
        self.running = False
        if hasattr(self, "_thread"):
            self._thread.join(timeout=0.5)

# تست سریع زمانی که فایل مستقل اجرا شود (خروجی فقط برای توسعه و تست محلی)
if __name__ == "__main__":
    q_out = queue.Queue()
    q_in = queue.Queue()
    a = VictimA(q_out, q_in, key=b"k")

    def demo_on_receive(tag, raw, plaintext):
        print("دریافت:", tag, "\nraw:", raw, "\nplaintext:", plaintext)

    a.start(demo_on_receive)
    a.send_text("Hello from A")
    # شبیه‌سازی عبور پیام از MITM (بدون MITM فعلی)
    try:
        time.sleep(0.5)
        tag, data = q_out.get_nowait()
        q_in.put((tag, data))
        time.sleep(0.5)
    finally:
        a.stop()
