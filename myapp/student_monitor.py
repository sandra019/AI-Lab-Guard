# import os
# import time
# import socket
# import psutil
# import requests
# from watchdog.observers import Observer
# from watchdog.events import FileSystemEventHandler
#
# # --- CONFIGURATION ---
# SERVER_URL = "http://127.0.0.1:8000/myapp/log_activity_api/"
# PC_ID = socket.gethostname()  # Hostname as Identity
#
# # മോണിറ്റർ ചെയ്യേണ്ട ഡെസ്ക്ടോപ്പ് പാത്ത് കണ്ടെത്തുന്നു
# desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
# if os.path.exists(os.path.join(os.path.expanduser('~'), 'OneDrive', 'Desktop')):
#     desktop_path = os.path.join(os.path.expanduser('~'), 'OneDrive', 'Desktop')
#
#
# # --- FILE TRACKING LOGIC ---
# class LabFileHandler(FileSystemEventHandler):
#     """ഫയൽ മാറ്റങ്ങൾ തത്സമയം നിരീക്ഷിക്കുന്നു"""
#
#     def on_created(self, event):
#         if not event.is_directory:
#             self.send_to_server([os.path.basename(event.src_path)], "CREATED")
#
#     def on_deleted(self, event):
#         if not event.is_directory:
#             self.send_to_server([os.path.basename(event.src_path)], "DELETED")
#
#     def on_modified(self, event):
#         if not event.is_directory:
#             # ചില സിസ്റ്റം ഫയലുകൾ ഒഴിവാക്കുന്നു
#             fname = os.path.basename(event.src_path)
#             if not (fname.startswith('~') or fname.endswith('.tmp')):
#                 self.send_to_server([fname], "OPENED/MODIFIED")
#
#     def send_to_server(self, file_list, operation):
#         payload = {
#             'mac': PC_ID,
#             'apps': [],  # ഫയൽ ഇവന്റുകളിൽ ആപ്പുകൾ അയക്കുന്നില്ല
#             'files': file_list,
#             'operation': operation
#         }
#         try:
#             requests.post(SERVER_URL, json=payload, timeout=5)
#             print(f"[FILE EVENT] {operation}: {file_list[0]}")
#         except Exception as e:
#             print(f"Error sending file log: {e}")
#
#
# # --- APP TRACKING LOGIC ---
# def get_running_apps():
#     """നിലവിൽ റൺ ചെയ്യുന്ന ആപ്പുകളുടെ ലിസ്റ്റ് എടുക്കുന്നു"""
#     apps = list(set([p.info['name'] for p in psutil.process_iter(['name']) if p.info['name']]))
#     return apps
#
#
# def send_app_logs():
#     """ആപ്പുകളുടെ ലിസ്റ്റ് കൃത്യമായ ഇടവേളകളിൽ അയക്കുന്നു"""
#     apps = get_running_apps()
#     payload = {
#         'mac': PC_ID,
#         'apps': apps,
#         'files': [],  # ആപ്പ് ഇവന്റുകളിൽ ഫയലുകൾ അയക്കുന്നില്ല
#         'operation': 'APP_MONITOR'
#     }
#     try:
#         response = requests.post(SERVER_URL, json=payload, timeout=5)
#         if response.status_code == 200:
#             print(f"[APP EVENT] Sent {len(apps)} apps.")
#     except Exception as e:
#         print(f"Error sending app log: {e}")
#
#
# # --- MAIN EXECUTION ---
# if __name__ == "__main__":
#     print(f"--- Lab Monitor Active ---")
#     print(f"PC Identity: {PC_ID}")
#     print(f"Monitoring Path: {desktop_path}")
#
#     # File Observer തുടങ്ങുന്നു
#     event_handler = LabFileHandler()
#     observer = Observer()
#     observer.schedule(event_handler, desktop_path, recursive=False)
#     observer.start()
#
#     last_app_check = 0
#
#     try:
#         while True:
#             current_time = time.time()
#
#             # ഓരോ 30 സെക്കൻഡിലും ആപ്പുകൾ ചെക്ക് ചെയ്യുന്നു
#             if current_time - last_app_check > 30:
#                 send_app_logs()
#                 last_app_check = current_time
#
#             time.sleep(1)  # CPU ഉപയോഗം കുറയ്ക്കാൻ
#
#     except KeyboardInterrupt:
#         observer.stop()
#         print("Monitoring stopped.")
#
#     observer.join()







# import os
# import time
# import socket
# import psutil
# import requests
# from watchdog.observers import Observer
# from watchdog.events import FileSystemEventHandler
#
# # --- CONFIGURATION ---
# SERVER_URL = "http://127.0.0.1:8000/myapp/log_activity_api/"
# PC_ID = socket.gethostname()
#
# # മുൻപ് അയച്ച ആപ്പുകൾ സേവ് ചെയ്യാൻ
# last_sent_apps = set()
#
# # ഡ്യൂപ്ലിക്കേഷൻ തടയാൻ ഓരോ ഇവന്റിന്റെയും സമയം സൂക്ഷിക്കുന്നു
# last_event_cache = {}
#
# # മോണിറ്റർ ചെയ്യേണ്ട പാത്ത് കണ്ടെത്തുന്നു
# desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
# if os.path.exists(os.path.join(os.path.expanduser('~'), 'OneDrive', 'Desktop')):
#     desktop_path = os.path.join(os.path.expanduser('~'), 'OneDrive', 'Desktop')
#
#
# # --- SMART SEND LOGIC ---
# def send_to_server(file_list=None, apps_list=None, operation="INFO"):
#     """സെർവറിലേക്ക് ഡാറ്റ അയക്കുന്നു, കൂടെ ഡ്യൂപ്ലിക്കേഷൻ തടയുന്നു"""
#     current_time = time.time()
#
#     if file_list:
#         filename = file_list[0]
#         # ഫയൽ പേരും ഓപ്പറേഷനും ചേർത്തുള്ള യൂണിക് കീ
#         event_key = f"{filename}-{operation}"
#
#         # ഒരേ ഫയലിൽ ഒരേ ഓപ്പറേഷൻ 2 സെക്കന്റിനുള്ളിൽ വന്നാൽ അത് ഒഴിവാക്കും
#         if event_key in last_event_cache:
#             if current_time - last_event_cache[event_key] < 2.0:
#                 return
#
#         last_event_cache[event_key] = current_time
#
#     payload = {
#         'mac': PC_ID,
#         'apps': apps_list if apps_list else [],
#         'files': file_list if file_list else [],
#         'operation': operation
#     }
#
#     try:
#         requests.post(SERVER_URL, json=payload, timeout=5)
#         if file_list:
#             print(f"[AI-FILE] {operation}: {file_list[0]}")
#     except Exception as e:
#         print(f"Connection Error: {e}")
#
#
# # --- FILE TRACKING LOGIC ---
# class LabFileHandler(FileSystemEventHandler):
#     def on_created(self, event):
#         if not event.is_directory:
#             send_to_server(file_list=[os.path.basename(event.src_path)], operation="CREATED")
#
#     def on_deleted(self, event):
#         if not event.is_directory:
#             send_to_server(file_list=[os.path.basename(event.src_path)], operation="DELETED")
#
#     def on_modified(self, event):
#         if not event.is_directory:
#             # ഫയൽ സേവ് ചെയ്യുമ്പോഴോ മാറ്റം വരുത്തുമ്പോഴോ ഉള്ള പ്രധാന ഇവന്റ്
#             send_to_server(file_list=[os.path.basename(event.src_path)], operation="MODIFIED")
#
#
# # --- APP TRACKING LOGIC ---
# def get_running_apps():
#     return set([p.info['name'] for p in psutil.process_iter(['name']) if p.info['name']])
#
#
# def send_smart_app_logs():
#     global last_sent_apps
#     current_apps = get_running_apps()
#     new_apps = current_apps - last_sent_apps
#
#     if new_apps:
#         send_to_server(apps_list=list(new_apps), operation='APP_OPENED')
#         last_sent_apps.update(new_apps)
#
#
# # --- MAIN EXECUTION ---
# if __name__ == "__main__":
#     print(f"--- AI Lab Guard: Monitor Active ---")
#     print(f"Monitoring Path: {desktop_path}")
#
#     event_handler = LabFileHandler()
#     observer = Observer()
#     observer.schedule(event_handler, desktop_path, recursive=False)
#     observer.start()
#
#     last_sent_apps = get_running_apps()
#
#     try:
#         while True:
#             send_smart_app_logs()
#             time.sleep(5)
#     except KeyboardInterrupt:
#         observer.stop()
#     observer.join()

import os
import sys
import time
import socket
import psutil
import requests
import tkinter as tk
from tkinter import messagebox
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# --- CONFIGURATION ---
SERVER_URL = "http://127.0.0.1:8000/myapp/log_activity_api/"
PC_ID = socket.gethostname()

# ബ്ലോക്ക് ചെയ്യേണ്ട ആപ്പുകളുടെ ലിസ്റ്റ് (ഇവിടെ ലിസ്റ്റ് ചെയ്യുക)
RESTRICTED_LIST = [
    'vlc.exe',
    'cmd.exe',
    'spotify.exe',
    'discord.exe',
    'telegram.exe',    # Telegram
    'chrome.exe',      # Google Chrome
    'msedge.exe',      # Microsoft Edge
    'brave.exe',       # Brave Browser
    'netflix.exe'      # Netflix (Windows App)
]

last_sent_apps = set()
last_event_cache = {}

desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
if os.path.exists(os.path.join(os.path.expanduser('~'), 'OneDrive', 'Desktop')):
    desktop_path = os.path.join(os.path.expanduser('~'), 'OneDrive', 'Desktop')


# --- ALERT LOGIC FOR STUDENT ---
def show_security_popup(app_name):
    """സ്റ്റുഡന്റിന് വാർണിംഗ് മെസ്സേജ് കാണിക്കുന്നു"""
    root = tk.Tk()
    root.withdraw()  # മെയിൻ വിൻഡോ കാണിക്കില്ല
    root.attributes("-topmost", True)  # മെസ്സേജ് ബോക്സ് എല്ലാത്തിനും മുകളിൽ വരാൻ
    messagebox.showerror("Security Violation",
                         f"ACCESS DENIED!\n\n'{app_name}' is a restricted application in this lab.")
    root.destroy()


# --- SMART SEND LOGIC ---
def send_to_server(file_list=None, apps_list=None, operation="INFO"):
    current_time = time.time()
    response = None
    # 1. ആപ്പുകൾ ചെക്ക് ചെയ്യുന്നു
    if apps_list:
        for app in apps_list:
            if app.lower() in RESTRICTED_LIST:
                # സ്റ്റുഡന്റിന് അലേർട്ട് നൽകുന്നു
                print(f"[!] Security Breach: {app}")
                show_security_popup(app)
                operation = "RESTRICTED_ACCESS"  # സെർവറിലേക്ക് അയക്കുന്ന ഓപ്പറേഷൻ പേര് മാറ്റുന്നു

    # 2. ഫയലുകൾ ചെക്ക് ചെയ്യുന്നു (Debounce Logic)
    if file_list:
        filename = file_list[0]
        if filename.startswith('~') or '.tmp' in filename.lower(): return

        event_key = f"{filename}-{operation}"
        if event_key in last_event_cache:
            if current_time - last_event_cache[event_key] < 2.0:
                return
        last_event_cache[event_key] = current_time

    payload = {
        'mac': PC_ID,
        'apps': apps_list if apps_list else [],
        'files': file_list if file_list else [],
        'operation': operation
    }

    try:
        # സെർവറിലേക്ക് അയക്കുന്നു (ഇവിടെയാണ് Admin/Assistant-ന് ലോഗ് എത്തുന്നത്)
        requests.post(SERVER_URL, json=payload, timeout=5)
        if response is not None and response.status_code == 200:
            result = response.json()
            # സെർവർ 'session_expired' എന്ന് പറഞ്ഞാൽ സ്ക്രിപ്റ്റ് നിർത്തുന്നു
            if result.get('status') == 'session_expired' or result.get('action') == 'TERMINATE_SCRIPT':
                print("[!] Lab session ended or no active allocation. Stopping monitor...")
                os._exit(0)  # സ്ക്രിപ്റ്റ് കംപ്ലീറ്റ് ആയി ക്ലോസ് ചെയ്യും

    except Exception as e:
        print(f"Connection Error: {e}")


# --- FILE TRACKING LOGIC ---
class LabFileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            send_to_server(file_list=[os.path.basename(event.src_path)], operation="CREATED")

    def on_deleted(self, event):
        if not event.is_directory:
            send_to_server(file_list=[os.path.basename(event.src_path)], operation="DELETED")

    def on_modified(self, event):
        if not event.is_directory:
            send_to_server(file_list=[os.path.basename(event.src_path)], operation="MODIFIED")


# --- APP TRACKING LOGIC ---
def get_running_apps():
    return set([p.info['name'] for p in psutil.process_iter(['name']) if p.info['name']])


def send_smart_app_logs():
    global last_sent_apps
    current_apps = get_running_apps()
    new_apps = current_apps - last_sent_apps

    if new_apps:
        send_to_server(apps_list=list(new_apps), operation='APP_OPENED')
        last_sent_apps.update(new_apps)


# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print(f"--- AI Lab Guard: Monitor Active ---")
    event_handler = LabFileHandler()
    observer = Observer()
    observer.schedule(event_handler, desktop_path, recursive=False)
    observer.start()

    last_sent_apps = get_running_apps()

    try:
        while True:
            send_smart_app_logs()
            time.sleep(5)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()