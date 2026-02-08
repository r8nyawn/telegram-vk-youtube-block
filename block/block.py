import os
import subprocess

sites_to_block = [
    "www.youtube.com", "youtube.com", "googlevideo.com", 
    "vk.com", "www.vk.com", "m.vk.com", "userapi.com",
    "web.telegram.org", "t.me", "telegram.org"
]

hosts_path = r"C:\Windows\System32\drivers\etc\hosts"
marker_start = "# blocker start\n"
marker_end = "# blocker end\n"

def run_cmd(command):
    try:
        subprocess.run(command, shell=True, check=True, capture_output=True)
    except Exception as e:
        print(f"Ошибка при выполнении {command}: {e}")

def block():
    with open(hosts_path, "r") as file:
        content = file.readlines()
    
    if marker_start in content:
        print("Сайты уже заблокированы")
        return

    with open(hosts_path, "a") as file:
        file.write("\n" + marker_start)
        for site in sites_to_block:
            file.write(f"127.0.0.1 {site}\n")
        file.write(marker_end)
    
    run_cmd("ipconfig /flushdns")
    print("Блокировка установлена")

def unblock():
    if not os.path.exists(hosts_path): return
    
    with open(hosts_path, "r") as file:
        lines = file.readlines()

    with open(hosts_path, "w") as file:
        for line in lines:
            is_blocked_line = any(site in line for site in sites_to_block)
            is_marker = marker_start in line or marker_end in line
            
            if not is_blocked_line and not is_marker:
                file.write(line)
            else:
                print(f"Удалено: {line.strip()}")
    
    # Сброс сети
    run_cmd("ipconfig /flushdns")
    run_cmd("netsh winsock reset")
    run_cmd("netsh int ip reset")
    
    print("\n" + "="*40)
    print("Сеть сброшена.")
    print("Перегрузи комп на всякий случай")
    print("="*40)

if __name__ == "__main__":
    print("1 - Заблокировать")
    print("2 - Разблокировать")
    
    choice = input("\nВыбери действие: ")

    try:
        if choice == "1":
            block()
        elif choice == "2":
            unblock()
        else:
            print("Неверный ввод.")
    except PermissionError:
        print("Запусти exe от имени администратора")
    
    input("\nНажмите Enter, чтобы закрыть окно...")