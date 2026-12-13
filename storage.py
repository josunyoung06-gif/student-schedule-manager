# 일정 완료 처리, 저장 및 불러오기
# ChatGPT의 초기 코드와 수정안을 활용했으며, 가독성 개선에도 AI를 활용함.

import json
import os
import tempfile
from contextlib import contextmanager
from copy import deepcopy
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parent / "schedules.json"


# 일정 완료 처리 (완료 취소는 팀 합의 후 결정)
def mark_completed(schedules, schedule_id):
    if type(schedule_id) is not int:
        print("오류: 일정 번호는 정수여야 합니다.")
        return schedules
    for schedule in schedules:
        if schedule["id"] == schedule_id:
            schedule["completed"] = True
            return schedules
    print(f"오류: 일정 번호 {schedule_id}을(를) 찾을 수 없습니다.")
    return schedules


# 일정 데이터 형식 확인
def _validate_schedules(schedules):
    if not isinstance(schedules, list):
        raise ValueError("저장 파일의 데이터는 일정 리스트여야 합니다.")

    required = ("id", "title", "type", "due_date", "priority", "completed")
    ids = set()
    for index, schedule in enumerate(schedules, 1):
        if not isinstance(schedule, dict):
            raise ValueError(f"{index}번째 일정이 딕셔너리가 아닙니다.")

        for key in required:
            if key not in schedule:
                raise ValueError(f"{index}번째 일정에 필수 항목이 없습니다.")

        schedule_id = schedule["id"]
        if type(schedule_id) is not int or schedule_id in ids:
            raise ValueError(f"{index}번째 일정의 ID가 올바르지 않거나 중복됩니다.")
        ids.add(schedule_id)

        if not isinstance(schedule["title"], str):
            raise ValueError(f"{index}번째 일정 제목이 문자열이 아닙니다.")
        if schedule["type"] not in ("assignment", "exam"):
            raise ValueError(f"{index}번째 일정 종류가 올바르지 않습니다.")
        if schedule["priority"] not in ("high", "medium", "low"):
            raise ValueError(f"{index}번째 일정 중요도가 올바르지 않습니다.")
        if type(schedule["completed"]) is not bool:
            raise ValueError(f"{index}번째 일정 완료 여부가 True/False가 아닙니다.")

        due_date = schedule["due_date"]
        if not isinstance(due_date, str):
            raise ValueError(f"{index}번째 일정 날짜가 문자열이 아닙니다.")
        try:
            parsed = date.fromisoformat(due_date)
        except ValueError as exc:
            raise ValueError(f"{index}번째 일정 날짜가 잘못되었습니다.") from exc
        if parsed.isoformat() != due_date:
            raise ValueError(f"{index}번째 일정 날짜 형식이 YYYY-MM-DD가 아닙니다.")


@contextmanager
def save_lock():
    """같은 폴더를 쓰는 CLI끼리 확인부터 파일 교체까지 한 번에 한 곳에서 진행한다."""
    # JSON은 교체되므로 고정된 별도 파일을 잠근다. 닫으면 풀리며 파일은 지우지 않는다.
    with DATA_FILE.with_name(".schedules.lock").open("a+b") as lock:
        try:
            if os.name == "nt":
                import msvcrt
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise OSError("저장 잠금을 얻지 못했습니다. 다른 창과 파일 권한을 확인하세요.") from exc
        yield


def _check_json_types(value):
    """JSON 변환 시 키나 값의 자료형이 바뀌는 입력을 거부한다."""
    if type(value) is dict:
        for key, child in value.items():
            if type(key) is not str:
                raise ValueError("저장할 JSON 객체의 키는 문자열이어야 합니다.")
            _check_json_types(child)
    elif type(value) is list:
        for child in value:
            _check_json_types(child)
    elif value is not None and type(value) not in (str, int, float, bool):
        raise TypeError("저장할 수 없는 JSON 자료형입니다.")


def _read_float(token):
    # JSON으로 다시 쓸 때 십진수 값이 달라지면 원본을 보호한다.
    value = float(token)
    try:
        if Decimal(token) == Decimal(str(value)):
            return value
    except InvalidOperation:
        pass
    raise ValueError("정밀도를 유지할 수 없는 실수입니다. 원본 숫자를 확인하세요.")


def _serialize_schedules(schedules):
    try:
        _check_json_types(schedules)
        _validate_schedules(schedules)
        # 시작할 때 복사할 수 없는 깊이의 자료로 기존 파일을 교체하지 않는다.
        for item in schedules:
            if len(item) > 6:
                deepcopy(item)
        return json.dumps(schedules, ensure_ascii=False, indent=2, allow_nan=False)
    except RecursionError as exc:
        raise ValueError("저장 데이터가 순환하거나 너무 깊게 중첩되어 있습니다.") from exc


# 일정 저장
def save_schedules(schedules):
    payload = _serialize_schedules(schedules)
    # 기존 파일은 임시 파일에 정상적으로 쓴 뒤에만 교체한다.
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=DATA_FILE.parent,
            prefix=".schedules-",
            suffix=".tmp",
            delete=False,
        ) as tmp:
            temp_path = Path(tmp.name)
            tmp.write(payload)
        os.replace(temp_path, DATA_FILE)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


def _unique_object(pairs):
    # dict로 바꾼 뒤에는 같은 이름의 앞선 값을 복구할 수 없다.
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("저장 파일에 중복된 JSON 키가 있습니다.")
        result[key] = value
    return result


# 일정 불러오기
def read_saved_file():
    """파일 부재와 저장된 빈 목록을 구분해야 하는 경우 사용한다."""
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            schedules = json.load(file, object_pairs_hook=_unique_object, parse_float=_read_float)
        _validate_schedules(schedules)
        # 추가 필드까지 포함해 저장할 수 없는 값(NaN, 무한대 등)은 거부한다.
        json.dumps(schedules, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except RecursionError as exc:
        raise ValueError("저장 데이터가 너무 깊게 중첩되어 있습니다.") from exc
    except (json.JSONDecodeError, UnicodeError) as exc:
        raise ValueError("저장 파일을 읽을 수 없습니다. 원본 파일을 확인하세요.") from exc
    return schedules


def load_schedules():
    try:
        return read_saved_file()
    except FileNotFoundError:
        return []
