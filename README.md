# Python Counter Monitor

A simple Python-based counting program that counts numbers from a starting point to a target value while showing progress, saving state, and monitoring system resource usage.

This project is designed for testing long-running Python loops, checking CPU/RAM usage, and safely resuming progress after interruption.

---

## Features

* Count from a start number to a target number
* Default target: `300,000,000`
* Save progress automatically
* Resume from the last saved number
* Pause and resume while running
* Change target number while running
* Change print interval while running
* Change delay speed while running
* View CPU and RAM usage
* Command-based control in the terminal

---

## Requirements

Python 3.8 or higher is recommended.

Install the required package:

```bash
pip install psutil
```

---

## File Structure

```bash
project/
├── counter.py
├── count_state.json
└── README.md
```

`count_state.json` is created automatically when the program saves progress.

---

## How to Run

Save the Python code as:

```bash
counter.py
```

Run it with:

```bash
python counter.py
```

On Windows, you can also use:

```bash
py counter.py
```

---

## Default Settings

```python
config = {
    "start": 1,
    "end": 300_000_000,
    "print_interval": 1_000_000,
    "save_interval": 1_000_000,
    "delay": 0.0,
}
```

| Setting          | Description                   |
| ---------------- | ----------------------------- |
| `start`          | Starting number               |
| `end`            | Target number                 |
| `print_interval` | How often progress is printed |
| `save_interval`  | How often progress is saved   |
| `delay`          | Delay per count loop          |

---

## Commands

While the program is running, you can type commands into the terminal.

### Show Current Status

```bash
status
```

Shows:

* Current number
* Target number
* Progress percentage
* Print interval
* Delay
* Pause status
* Total CPU usage
* Program CPU usage
* Total RAM usage
* Program RAM usage

---

### Pause Counting

```bash
pause
```

Temporarily pauses the counter.

---

### Resume Counting

```bash
resume
```

Resumes the counter after pausing.

---

### Change Target Number

```bash
end 500000000
```

Changes the target number while the program is running.

---

### Change Print Interval

```bash
interval 100000
```

Changes how often the program prints progress.

Example:

```bash
interval 100000
```

This prints progress every 100,000 counts.

---

### Change Delay

```bash
delay 0.001
```

Adds delay to slow down the counting loop.

Examples:

```bash
delay 0
```

Runs as fast as possible.

```bash
delay 0.001
```

Slows the loop slightly so progress is easier to observe.

---

### Save Manually

```bash
save
```

Saves the current progress to `count_state.json`.

---

### Show Help

```bash
help
```

Displays the command list again.

---

### Quit Safely

```bash
quit
```

Saves the current progress and exits the program.

---

## Resume Behavior

The program automatically checks for this file:

```bash
count_state.json
```

If the file exists, the program loads the saved number and continues from that point.

Example:

```bash
[불러오기 완료] 15,000,000부터 이어서 시작합니다.
```

If the save file does not exist, the program starts from the default start number.

---

## Example Output

```bash
현재: 1,000,000 / 300,000,000 (0.333333%) | 경과 시간: 0.42초
현재: 2,000,000 / 300,000,000 (0.666667%) | 경과 시간: 0.84초
현재: 3,000,000 / 300,000,000 (1.000000%) | 경과 시간: 1.26초
```

Status command example:

```bash
========== 현재 상태 ==========
현재 숫자       : 10,000,000
목표 숫자       : 300,000,000
진행률          : 3.333333%
출력 간격       : 1,000,000
딜레이          : 0.0
일시정지 상태   : 아니오
--------------------------------
전체 CPU 사용률 : 14.2%
프로그램 CPU    : 98.5%
전체 RAM 사용률 : 42.1%
전체 RAM 사용량 : 6.72GB / 15.85GB
프로그램 RAM    : 18.43MB
================================
```

---

## Notes

This program counts one number at a time.

Printing every single number would make the program extremely slow, so the program only prints progress at the configured interval.

For example:

```python
"print_interval": 1_000_000
```

means the program prints once every 1,000,000 counts.

---

## Performance Tips

For maximum speed:

```bash
delay 0
```

For easier observation:

```bash
delay 0.001
```

For less terminal output:

```bash
interval 1000000
```

For more frequent terminal output:

```bash
interval 100000
```

---

## Important Warning

If the program is running very fast, CPU usage may become high.

This is normal because the loop is continuously counting numbers.

To reduce CPU load, add a small delay:

```bash
delay 0.001
```

or

```bash
delay 0.01
```

---

## License

This project is free to use, modify, and distribute.
