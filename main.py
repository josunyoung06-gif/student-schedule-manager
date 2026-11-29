from schedule import (
    add_schedule,
    edit_schedule,
    delete_schedule,
    list_schedules
)

from deadline import (
    calculate_dday,
    sort_by_deadline,
    sort_by_priority
)

from storage import (
    mark_completed,
    save_schedules,
    load_schedules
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

        print(f'{schedule["title"]}: {dday} ({status})')


# 메인 프로그램
def main():
    schedules = []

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
                save_schedules(schedules)
                print("일정이 저장되었습니다.")
            except (ValueError, OSError) as e:
                print(f"저장 오류: {e}")

        elif choice == "10":
            try:
                schedules = load_schedules()
                print("일정을 불러왔습니다.")
                list_schedules(schedules)
            except (ValueError, OSError) as e:
                print(f"불러오기 오류: {e}")

        elif choice == "0":
            print("프로그램을 종료합니다.")
            break

        else:
            print("올바른 메뉴 번호를 입력해 주세요.")


if __name__ == "__main__":
    main()