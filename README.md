# aitest
công cụ check videos ai
Ứng dụng dừng do Windows console chưa bật UTF-8 trong các dòng thông báo tiếng Việt. Mình sẽ khởi động bằng UTF-8 để xác nhận app thực sự chạy được.

Ran terminal command: Set-Location 'C:\Users\ngohu\Downloads\DOAN_TTNT\DOAN_TTNT\DOAN_TTNT'; $env:PYTHONUTF8='1'; $env:PYTHONIOENCODING='utf-8'; & 'C:\Users\ngohu\Downloads\DOAN_TTNT\DOAN_TTNT\venv\Scripts\python.exe' app.py

Ran terminal command: Start-Sleep -Seconds 8; try { $r = Invoke-WebRequest -Uri 'http://127.0.0.1:5000/' -UseBasicParsing -TimeoutSec 15; Write-Output "HTTP $($r.StatusCode)" } catch { Write-Output $_.Exception.Message; exit 1 }

Ứng dụng đang chạy tại:

**http://127.0.0.1:5000**

Cách chạy lần sau trên PowerShell:

```powershell
cd "C:\Users\ngohu\Downloads\DOAN_TTNT\DOAN_TTNT\DOAN_TTNT"
$env:PYTHONUTF8="1"
$env:PYTHONIOENCODING="utf-8"
& "C:\Users\ngohu\Downloads\DOAN_TTNT\DOAN_TTNT\venv\Scripts\python.exe" app.py
```

Sau đó mở: http://127.0.0.1:5000

Lưu ý: môi trường `venv` nằm trong thư mục dự án con hiện đang trỏ đến máy cũ nên không sử dụng được; đã dùng môi trường `venv` ở thư mục cha. Tệp khởi động là `app.py`.
