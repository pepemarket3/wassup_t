import os
import time
import json
import psutil
import threading

# =========================
# 기본 설정
# =========================

SAVE_FILE = "count_state.json"

config = {
    "start": 1,
    "end": 300_000_000,
    "print_interval": 1_000_000,   # 몇 개마다 출력할지
    "save_interval": 1_000_000,    # 몇 개마다 저장할지
    "delay": 0.0,                  # 너무 빠르면 0, 천천히 보고 싶으면 0.001 등
}

state = {
    "current": config["start"],
    "paused": False,
    "running": True,
}

lock = threading.Lock()


# =========================
# 저장 / 불러오기
# =========================

def save_state():
    with lock:
        data = {
            "current": state["current"],
            "end": config["end"],
            "print_interval": config["print_interval"],
            "save_interval": config["save_interval"],
            "delay": config["delay"],
        }

    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def load_state():
    if not os.path.exists(SAVE_FILE):
        return

    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

        with lock:
            state["current"] = data.get("current", config["start"])
            config["end"] = data.get("end", config["end"])
            config["print_interval"] = data.get("print_interval", config["print_interval"])
            config["save_interval"] = data.get("save_interval", config["save_interval"])
            config["delay"] = data.get("delay", config["delay"])

        print(f"[불러오기 완료] {state['current']:,}부터 이어서 시작합니다.")

    except Exception as e:
        print(f"[경고] 저장 파일을 불러오지 못했습니다: {e}")


# =========================
# 시스템 자원 표시
# =========================

def get_system_usage():
    process = psutil.Process(os.getpid())

    cpu_total = psutil.cpu_percent(interval=0.2)
    memory_total = psutil.virtual_memory()

    process_memory = process.memory_info().rss / 1024 / 1024
    process_cpu = process.cpu_percent(interval=0.2)

    return {
        "cpu_total": cpu_total,
        "ram_total_percent": memory_total.percent,
        "ram_total_used_gb": memory_total.used / 1024 / 1024 / 1024,
        "ram_total_gb": memory_total.total / 1024 / 1024 / 1024,
        "process_memory_mb": process_memory,
        "process_cpu": process_cpu,
    }


def print_status():
    with lock:
        current = state["current"]
        end = config["end"]
        interval = config["print_interval"]
        delay = config["delay"]
        paused = state["paused"]

    progress = (current / end) * 100 if end > 0 else 0
    usage = get_system_usage()

    print("\n========== 현재 상태 ==========")
    print(f"현재 숫자       : {current:,}")
    print(f"목표 숫자       : {end:,}")
    print(f"진행률          : {progress:.6f}%")
    print(f"출력 간격       : {interval:,}")
    print(f"딜레이          : {delay}")
    print(f"일시정지 상태   : {'예' if paused else '아니오'}")
    print("--------------------------------")
    print(f"전체 CPU 사용률 : {usage['cpu_total']:.1f}%")
    print(f"프로그램 CPU    : {usage['process_cpu']:.1f}%")
    print(f"전체 RAM 사용률 : {usage['ram_total_percent']:.1f}%")
    print(f"전체 RAM 사용량 : {usage['ram_total_used_gb']:.2f}GB / {usage['ram_total_gb']:.2f}GB")
    print(f"프로그램 RAM    : {usage['process_memory_mb']:.2f}MB")
    print("================================\n")


# =========================
# 명령어 입력 스레드
# =========================

def command_loop():
    help_text = """
사용 가능한 명령어:

status              현재 진행 상황과 시스템 자원 보기
pause               카운트 일시정지
resume              카운트 재개
end 숫자            목표 숫자 변경 예: end 500000000
interval 숫자       출력 간격 변경 예: interval 100000
delay 초            반복 딜레이 변경 예: delay 0.001
save                현재 상태 저장
help                명령어 다시 보기
quit                저장 후 종료
"""

    print(help_text)

    while True:
        cmd = input("명령어 입력 > ").strip()

        if not cmd:
            continue

        parts = cmd.split()
        command = parts[0].lower()

        if command == "status":
            print_status()

        elif command == "pause":
            with lock:
                state["paused"] = True
            print("[일시정지] 카운트를 멈췄습니다.")

        elif command == "resume":
            with lock:
                state["paused"] = False
            print("[재개] 카운트를 다시 시작합니다.")

        elif command == "end":
            if len(parts) < 2:
                print("예: end 500000000")
                continue

            try:
                new_end = int(parts[1])
                with lock:
                    config["end"] = new_end
                print(f"[변경 완료] 목표 숫자: {new_end:,}")
            except ValueError:
                print("숫자를 입력해야 합니다.")

        elif command == "interval":
            if len(parts) < 2:
                print("예: interval 100000")
                continue

            try:
                new_interval = int(parts[1])
                if new_interval <= 0:
                    print("1 이상의 숫자를 입력하세요.")
                    continue

                with lock:
                    config["print_interval"] = new_interval
                print(f"[변경 완료] 출력 간격: {new_interval:,}")
            except ValueError:
                print("숫자를 입력해야 합니다.")

        elif command == "delay":
            if len(parts) < 2:
                print("예: delay 0.001")
                continue

            try:
                new_delay = float(parts[1])
                if new_delay < 0:
                    print("0 이상의 숫자를 입력하세요.")
                    continue

                with lock:
                    config["delay"] = new_delay
                print(f"[변경 완료] 딜레이: {new_delay}")
            except ValueError:
                print("숫자를 입력해야 합니다.")

        elif command == "save":
            save_state()
            print("[저장 완료] 현재 상태를 저장했습니다.")

        elif command == "help":
            print(help_text)

        elif command == "quit":
            save_state()
            with lock:
                state["running"] = False
            print("[종료] 현재 상태를 저장하고 종료합니다.")
            break

        else:
            print("알 수 없는 명령어입니다. help를 입력해보세요.")


# =========================
# 카운트 실행
# =========================

def count_loop():
    start_time = time.time()

    while True:
        with lock:
            running = state["running"]
            paused = state["paused"]
            current = state["current"]
            end = config["end"]
            print_interval = config["print_interval"]
            save_interval = config["save_interval"]
            delay = config["delay"]

        if not running:
            break

        if paused:
            time.sleep(0.2)
            continue

        if current > end:
            print("[완료] 목표 숫자까지 카운트했습니다.")
            save_state()
            break

        # 여기서 실제로 하나씩 카운트합니다.
        # 모든 숫자를 print하면 너무 느리기 때문에 지정 간격마다만 표시합니다.
        if current % print_interval == 0:
            elapsed = time.time() - start_time
            progress = (current / end) * 100 if end > 0 else 0

            print(
                f"현재: {current:,} / {end:,} "
                f"({progress:.6f}%) | 경과 시간: {elapsed:.2f}초"
            )

        if current % save_interval == 0:
            save_state()

        with lock:
            state["current"] += 1

        if delay > 0:
            time.sleep(delay)


# =========================
# 메인 실행
# =========================

def main():
    load_state()

    command_thread = threading.Thread(target=command_loop, daemon=True)
    command_thread.start()

    count_loop()


if __name__ == "__main__":
    main()
