"""
简单内网穿透 - 使用 serveo.net (无需注册)
把本地 3002 端口暴露到公网
运行: python tunnel.py
"""
import subprocess, sys, os

PORT = 3002
SUBDOMAIN = "volleyball"  # 可选自定义子域名

cmd = f'ssh -o StrictHostKeyChecking=no -o ServerAliveInterval=60 -R {SUBDOMAIN}:80:localhost:{PORT} serveo.net'

print(f"""
╔══════════════════════════════════════╗
║  🏐 小排圈 - 公网隧道             ║
║  正在建立连接...                 ║
║                                    ║
║  公网地址:                        ║
║  https://{SUBDOMAIN}.serveo.net      ║
║                                    ║
║  按 Ctrl+C 停止                   ║
╚══════════════════════════════════════╝
""")

try:
    subprocess.run(cmd, shell=True)
except KeyboardInterrupt:
    print("\n隧道已关闭")
