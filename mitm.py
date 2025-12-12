# mitm.py
# کلاس ManInTheMiddle برای شبیه‌سازی شنود، رمزگشایی، تغییر و رمزگذاری دوباره.
# بدون وابستگی خارجی و فقط با queue ،threading و XOR آموزشی.

import threading
import queue
import time

# همان الگوریتم XOR آموزشی

def xor_encrypt(data: bytes, key: bytes) -> bytes:
    return bytes([b ^ key[i % len(key)] for i, b in enumerate(data)])

class ManInTheMiddle:
    """شبیه‌ساز مرد میانی.
    - پیام‌ها را از A و B دریافت می‌کند.
    - رمزگشایی می‌کند.
    - در صورت نیاز تغییر می‌دهد.
    - دوباره رمزگذاری می‌کند.
    - آن‌ها را به مقصد می‌فرستد.
    """

    def __init__(self,
                 a_to_m_queue: queue.Queue,
                 m_to_b_queue: queue.Queue,
                 b_to_m_queue: queue.Queue,
                 m_to_a_queue: queue.Queue,
                 key: bytes = b"secret"):

        self.a_to_m = a_to_m_queue
        self.m_to_b = m_to_b_queue
        self.b_to_m = b_to_m_queue
        self.m_to_a = m_to_a_queue

        self.key = key
        self.running = False
        self.modify_callback = None   # تابعی برای تغییر پیام (اختیاری)
        self.visual_callback = None   # برای گزارش گرافیکی هر مرحله

    def set_modify_callback(self, func):
        """تابع تغییر پیام: func(tag, plaintext) → new_plaintext"""
        self.modify_callback = func

    def set_visual_callback(self, func):
        """تابع گزارش مراحل گرافیکی."""
        self.visual_callback = func

    def _process_loop(self):
        while self.running:
            # پیام از A → B
            try:
                tag, data = self.a_to_m.get(timeout=0.1)
                self._handle_flow("A->B", data, self.m_to_b)
            except queue.Empty:
                pass

            # پیام از B → A
            try:
                tag, data = self.b_to_m.get(timeout=0.1)
                self._handle_flow("B->A", data, self.m_to_a)
            except queue.Empty:
                pass

    def _handle_flow(self, direction: str, cipher: bytes, outgoing_queue: queue.Queue):
        # مرحله ۱: ورود پیام رمز شده
        if self.visual_callback:
            self.visual_callback(direction, "encrypted_in", cipher)

        # مرحله ۲: رمزگشایی
        try:
            plaintext = xor_encrypt(cipher, self.key).decode("utf-8")
        except Exception:
            plaintext = "[decode error]"

        if self.visual_callback:
            self.visual_callback(direction, "decrypted", plaintext)

        # مرحله ۳: تغییر پیام (اختیاری)
        if self.modify_callback:
            plaintext = self.modify_callback(direction, plaintext)
            if self.visual_callback:
                self.visual_callback(direction, "modified", plaintext)

        # مرحله ۴: رمزگذاری دوباره
        new_cipher = xor_encrypt(plaintext.encode("utf-8"), self.key)

        if self.visual_callback:
            self.visual_callback(direction, "encrypted_out", new_cipher)

        outgoing_queue.put((direction, new_cipher))

    def start(self):
        if self.running:
            return
        self.running = True
        self._thread = threading.Thread(target=self._process_loop, daemon=True)
        self._thread.start()

    def stop(self):
        self.running = False
        if hasattr(self, "_thread"):
            self._thread.join(timeout=0.5)

# تست سریع
if __name__ == "__main__":
    q_a_m = queue.Queue()
    q_m_b = queue.Queue()
    q_b_m = queue.Queue()
    q_m_a = queue.Queue()

    mitm = ManInTheMiddle(q_a_m, q_m_b, q_b_m, q_m_a)

    def visual(direction, stage, data):
        print(f"[{direction}] {stage}: {data}")

    def modify(direction, text):
        return text + " (MITM edited)"

    mitm.set_visual_callback(visual)
    mitm.set_modify_callback(modify)
    mitm.start()

    q_a_m.put(("A->B", xor_encrypt(b"Hello B", b"secret")))
    q_b_m.put(("B->A", xor_encrypt(b"Hello A", b"secret")))

    time.sleep(1)
    mitm.stop()