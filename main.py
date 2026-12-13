import json
from copy import deepcopy

from schedule import (
    add_schedule,
    edit_schedule,
    delete_schedule,
    list_schedules,
    display_title
)

from deadline import (
    calculate_dday,
    sort_by_deadline,
    sort_by_priority
)

from storage import (
    mark_completed,
    save_schedules,
    save_lock,
    read_saved_file
)


# D-Day 확인
def show_dday(schedules):
    if not schedules:
        print("등록된 일정이 없습니다.")
        return

    print("\n===== D-Day 확인 =====")

    for schedule in schedules:
        days = calculate_dday(schedule["due_date"])

        if days > 0:
            dday = f"D-{days}"
        elif days == 0:
            dday = "D-Day"
        else:
            dday = f"D+{abs(days)}"

        status = "완료" if schedule["completed"] else "미완료"

        print(f'{display_title(schedule["title"])}: {dday} ({status})')


def _disk_data():
    # 파일 없음(None)과 저장된 빈 목록([])을 구분한다.
    try:
        return read_saved_file()
    except FileNotFoundError:
        return None


# 메인 프로그램
def main():
    try:
        saved = _disk_data()
        # 수정과 완료는 같은 딕셔너리를 바꾸므로 마지막 저장 상태를 따로 복사한다.
        schedules = deepcopy(saved) if saved is not None else []
    except RecursionError:
        print("불러오기 오류: 데이터가 너무 깊게 중첩되어 있습니다. 원본 보호를 위해 종료합니다.")
        return 1
    except (ValueError, OSError) as e:
        print(f"불러오기 오류: {e}")
        print("원본 보호를 위해 종료합니다. schedules.json을 백업한 뒤 확인해 주세요.")
        return 1

    if schedules:
        print(f"저장된 일정 {len(schedules)}건을 불러왔습니다.")

    while True:
        print("\n===== 대학생 과제 및 시험 일정 관리 =====")
        print("1. 일정 등록")
        print("2. 일정 수정")
        print("3. 일정 삭제")
        print("4. 일정 목록 조회")
        print("5. D-Day 확인")
        print("6. 마감일순 정렬")
        print("7. 중요도순 정렬")
        print("8. 일정 완료 처리")
        print("9. 일정 저장")
        print("10. 일정 불러오기")
        print("0. 종료")

        choice = input("\n메뉴를 선택하세요: ")

        if choice == "1":
            schedules = add_schedule(schedules)

        elif choice == "2":
            schedules = edit_schedule(schedules)

        elif choice == "3":
            schedules = delete_schedule(schedules)

        elif choice == "4":
            list_schedules(schedules)

        elif choice == "5":
            show_dday(schedules)

        elif choice == "6":
            schedules = sort_by_deadline(schedules)
            print("마감일순으로 정렬했습니다.")
            list_schedules(schedules)

        elif choice == "7":
            schedules = sort_by_priority(schedules)
            print("중요도순으로 정렬했습니다.")
            list_schedules(schedules)

        elif choice == "8":
            list_schedules(schedules)

            if not schedules:
                continue

            try:
                schedule_id = int(input("완료할 일정 번호: "))

                if any(s["id"] == schedule_id for s in schedules):
                    schedules = mark_completed(schedules, schedule_id)
                    print("일정이 완료 처리되었습니다.")
                else:
                    print("해당 일정이 존재하지 않습니다.")

            except ValueError:
                print("숫자를 입력해 주세요.")

        elif choice == "9":
            try:
                if saved and not schedules:
                    if input("기존 일정을 모두 지우고 저장할까요? (y/N): ").strip().lower() != "y":
                        continue
                # 상태 복사가 실패하면 파일을 교체하지 않는다.
                snapshot = deepcopy(schedules)
                # 사용자 응답을 기다리는 동안은 잠그지 않는다.
                with save_lock():
                    # 1, 1.0, true를 구분하되 키 순서와 들여쓰기는 무시한다.
                    if json.dumps(_disk_data(), sort_keys=True) != json.dumps(saved, sort_keys=True):
                        print("파일이 변경되었습니다. 저장을 중단합니다. 현재 목록과 파일을 확인해 주세요.")
                        continue
                    save_schedules(snapshot)
                saved = snapshot
                print("일정이 저장되었습니다.")
            except RecursionError:
                print("저장 오류: 데이터가 너무 깊게 중첩되어 있습니다. 현재 일정을 유지합니다.")
            except (ValueError, OSError) as e:
                print(f"저장 오류: {e}")

        elif choice == "10":
            try:
                loaded = read_saved_file()
                if schedules != (saved or []):
                    if input("미저장 변경을 버리고 불러올까요? (y/N): ").strip().lower() != "y":
                        continue
                    # 확인하는 동안 바뀌거나 사라진 파일을 다시 확인한다.
                    loaded = read_saved_file()
                saved = deepcopy(loaded)
                schedules = loaded
                print("일정을 불러왔습니다.")
                list_schedules(schedules)
            except RecursionError:
                print("불러오기 오류: 데이터가 너무 깊게 중첩되어 있습니다. 현재 일정을 유지합니다.")
            except FileNotFoundError:
                print("저장 파일이 없습니다. 현재 일정을 유지합니다.")
            except (ValueError, OSError) as e:
                print(f"불러오기 오류: {e}")

        elif choice == "0":
            if schedules != (saved or []):
                if input("미저장 변경을 버리고 종료할까요? (y/N): ").strip().lower() != "y":
                    continue
            print("프로그램을 종료합니다.")
            break

        else:
            print("올바른 메뉴 번호를 입력해 주세요.")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (EOFError, KeyboardInterrupt):
        print("\n입력이 중단되어 종료합니다. 마지막 저장 이후의 변경은 유실될 수 있습니다.")
        raise SystemExit(130)
