import sys
from datetime import datetime

from rich import box
from rich.cells import cell_len
from rich.console import Console
from rich.table import Table
from rich.text import Text


# 날짜 입력 및 형식 확인
def input_due_date():
    while True:
        due_date = input("마감일 (YYYY-MM-DD): ")

        try:
            date = datetime.strptime(due_date, "%Y-%m-%d")
            return date.date().isoformat()
        except ValueError:
            print("올바른 날짜를 입력해 주세요.")


def _input_title(prompt):
    while True:
        title = input(prompt)
        if title.strip():
            return title
        print("일정 이름을 입력해 주세요.")


# 일정 등록
def add_schedule(schedules):
    title = _input_title("일정 이름: ")

    while True:
        schedule_type = input("일정 유형 (assignment/exam): ")
        if schedule_type in ["assignment", "exam"]:
            break
        print("올바른 일정 유형을 입력해 주세요.")

    due_date = input_due_date()

    while True:
        priority = input("중요도 (high/medium/low): ")
        if priority in ["high", "medium", "low"]:
            break
        print("올바른 중요도를 입력해 주세요.")

    if len(schedules) == 0:
        schedule_id = 1
    else:
        schedule_id = max(s["id"] for s in schedules) + 1

    # 현재 Python이 출력하거나 JSON에 저장할 수 없는 번호는 추가하지 않는다.
    try:
        str(schedule_id)
    except ValueError:
        print("새 일정 번호가 Python의 자릿수 한도를 초과하여 등록하지 않았습니다.")
        return schedules

    schedule = {
        "id": schedule_id,
        "title": title,
        "type": schedule_type,
        "due_date": due_date,
        "priority": priority,
        "completed": False
    }

    schedules.append(schedule)
    print("일정이 등록되었습니다.")

    return schedules


def display_title(title):
    """표, 세로 목록, D-Day에만 쓸 문자열을 만든다. 저장된 제목은 유지한다."""
    text = "".join(
        ch if ch.isprintable() or ch == "\u200d" else ch.encode("unicode_escape").decode("ascii")
        for ch in title.replace("\\", "\\\\")
    )
    encoding = getattr(sys.stdout, "encoding", None) or "utf-8"
    return text.encode(encoding, errors="backslashreplace").decode(encoding)


# 일정 목록 조회
def list_schedules(schedules):
    if len(schedules) == 0:
        print("등록된 일정이 없습니다.")
        return

    console = Console()
    # SIMPLE 표의 나머지 네 열(10, 10, 6, 6), 좌우 여백 12칸과 표 양끝과 열 사이 7칸.
    fixed_width = 10 + 10 + 6 + 6 + 12 + 7
    id_width = max(4, max(len(str(s["id"])) for s in schedules))
    titles = [display_title(s["title"]) for s in schedules]
    title_width = max(8, max(cell_len(title) for title in titles))
    if console.width >= max(72, fixed_width + id_width + title_width):
        table = Table(title="일정 목록", box=box.SIMPLE, header_style="bold cyan")
        table.add_column("번호", justify="right")
        table.add_column("이름", min_width=8)
        for column in ("유형", "마감일", "중요도", "상태"):
            table.add_column(column, no_wrap=True)
        colors = {"high": "bold red", "medium": "yellow", "low": "cyan"}
        for schedule, title in zip(schedules, titles):
            priority = schedule["priority"]
            status = Text("완료", style="green") if schedule["completed"] else Text("미완료")
            table.add_row(
                str(schedule["id"]), Text(title),
                schedule["type"], schedule["due_date"],
                Text(priority, style=colors[priority]), status,
            )
        console.print(table)
        return

    # 폭이 좁으면 열이 잘리지 않도록 기존 세로 목록을 사용한다.
    print("\n===== 일정 목록 =====")

    for schedule, title in zip(schedules, titles):
        if schedule["completed"]:
            status = "완료"
        else:
            status = "미완료"

        print(f'번호: {schedule["id"]}')
        print(f'이름: {title}')
        print(f'유형: {schedule["type"]}')
        print(f'마감일: {schedule["due_date"]}')
        print(f'중요도: {schedule["priority"]}')
        print(f'상태: {status}')
        print("--------------------")


# 일정 수정
def edit_schedule(schedules):
    list_schedules(schedules)

    if len(schedules) == 0:
        return schedules

    try:
        schedule_id = int(input("수정할 일정 번호: "))
    except ValueError:
        print("숫자를 입력해 주세요.")
        return schedules

    for schedule in schedules:
        if schedule["id"] == schedule_id:
            title = _input_title("새로운 일정 이름: ")

            while True:
                schedule_type = input("새로운 유형 (assignment/exam): ")
                if schedule_type in ["assignment", "exam"]:
                    break
                print("올바른 유형을 입력해 주세요.")

            due_date = input_due_date()

            while True:
                priority = input("새로운 중요도 (high/medium/low): ")
                if priority in ["high", "medium", "low"]:
                    break
                print("올바른 중요도를 입력해 주세요.")

            # 입력이 중단되더라도 이전 일정의 일부만 바뀌지 않게 한다.
            schedule.update(title=title, type=schedule_type, due_date=due_date, priority=priority)
            print("일정이 수정되었습니다.")
            return schedules

    print("해당 일정이 존재하지 않습니다.")
    return schedules


# 일정 삭제
def delete_schedule(schedules):
    list_schedules(schedules)

    if len(schedules) == 0:
        return schedules

    try:
        schedule_id = int(input("삭제할 일정 번호: "))
    except ValueError:
        print("숫자를 입력해 주세요.")
        return schedules

    for schedule in schedules:
        if schedule["id"] == schedule_id:
            schedules.remove(schedule)
            print("일정이 삭제되었습니다.")
            return schedules

    print("해당 일정이 존재하지 않습니다.")
    return schedules
