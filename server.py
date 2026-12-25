import time
from http.server import HTTPServer, BaseHTTPRequestHandler
import serial

PORT = "COM3"   # Windows: COMx из Arduino IDE 
                # Linux: /dev/ttyUSB0 или /dev/ttyACM0
                # порт см. в настройках
ser = serial.Serial(PORT, 9600, timeout=1)
time.sleep(2)  
ser.reset_input_buffer()

def led(cmd):
    ser.write((cmd or "s").encode())
    return ser.readline().decode().strip() or "0"

PAGE = """<!DOCTYPE html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>LED</title>
<style>
 body{background:#0a0f0a;color:#33ff66;font-family:monospace;display:flex;
      flex-direction:column;align-items:center;justify-content:center;
      height:100vh;margin:0}
 h1{font-size:20px;letter-spacing:2px}
 .btn{background:#0a0f0a;color:#33ff66;border:2px solid #33ff66;
      padding:16px 32px;font-family:monospace;font-size:18px;
      margin:8px;cursor:pointer}
 .btn:active{background:#33ff66;color:#0a0f0a}
 #state{margin-top:16px}
</style></head><body>
<h1>ARDUINO :: LED CONTROL</h1>
<div>
 <button class="btn" onclick="cmd('on')">ON</button>
 <button class="btn" onclick="cmd('off')">OFF</button>
</div>
<div id="state">LED: ?</div>
<script>
async function cmd(c){
  const r = await fetch('/' + c);
  const v = await r.text();
  document.getElementById('state').textContent = 'LED: ' + (v === '1' ? 'ON' : 'OFF');
}
cmd('state');
</script>
</body></html>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/on", "/off", "/state"):
            cmd = {"/on": "1", "/off": "0", "/state": None}[self.path]
            body, ctype = led(cmd).encode(), "text/plain"
        else:
            body, ctype = PAGE.encode("utf-8"), "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass

print("http://localhost:8000")
HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
