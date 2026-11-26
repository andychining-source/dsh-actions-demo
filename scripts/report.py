import platform, shutil, subprocess, datetime, sys

def sh(cmd):
    try:
        return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception as e:
        return f"(failed: {e})"

now = datetime.datetime.now(datetime.timezone.utc)
print("# Runner 实测报告\n")
print(f"- 生成时间（UTC）：`{now:%Y-%m-%d %H:%M:%S}`")
print(f"- 运行环境：`{platform.system()} {platform.release()} / {platform.machine()}`")
print(f"- Python：`{platform.python_version()}`")
print(f"- CPU 核数：`{sh('nproc')}`")
print(f"- 内存：`{sh("free -m | awk 'NR==2{print $2\" MB total\"}'")}`")
print(f"- 根分区：`{sh("df -h / | awk 'NR==2{print $4\" free of \"$2}'")}`")
print(f"- 预装 LibreOffice：`{sh('command -v soffice || echo 没有')}`")
print(f"- 预装 Node：`{sh('node --version 2>/dev/null || echo 没有')}`")
print(f"- GitHub runner 标识：`{sh('echo $RUNNER_NAME') or "(本步骤未注入)"}`")
print(f"- 复现性：runner 每次都是全新虚拟机，本文件靠 commit 才活下来")
