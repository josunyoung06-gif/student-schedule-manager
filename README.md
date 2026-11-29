
# 대학생 과제 및 시험 일정 관리 프로그램

## 1. 프로젝트 소개

대학생들이 과제와 시험 일정을 효율적으로 관리할 수 있도록 돕는 Python 기반 일정 관리 프로그램입니다.

사용자는 일정 등록, 수정, 삭제 및 조회 기능을 통해 학업 일정을 관리할 수 있으며, D-Day 계산과 마감일 및 중요도에 따른 정렬 기능을 활용하여 일정의 우선순위를 확인할 수 있습니다.

## 2. 주요 기능

1. 과제 및 시험 일정 등록
2. 등록된 일정 수정
3. 등록된 일정 삭제
4. 전체 일정 목록 조회
5. D-Day 자동 계산 및 확인
6. 마감일순 일정 정렬
7. 중요도순 일정 정렬
8. 일정 완료 처리
9. 일정 데이터 저장
10. 저장된 일정 불러오기

## 3. 팀원별 역할 분담

### 팀장: main.py
- 프로그램 실행 메뉴 구현
- 전체 기능 연결 및 통합
- 통합 테스트 진행
- GitHub 관리 및 README 작성

### 팀원 1: schedule.py
- 일정 등록·수정·삭제·조회 기능 구현
- 일정 입력값 유효성 검사
- 일정 관리 모듈 독립 테스트

### 팀원 2: deadline.py
- D-Day 계산 기능 구현
- 마감일순 정렬 기능 구현
- 중요도순 정렬 기능 구현

### 팀원 3: storage.py
- 일정 완료 처리 기능 구현
- 일정 저장 및 불러오기 기능 구현
- 저장 데이터 유효성 검사 및 예외 처리
- 저장 관리 모듈 자동화 단위 테스트

## 4. 개발 환경

- 개발 언어: Python 3
- 통합 테스트 환경: Python 3.14.6
- 운영체제: Windows
- 개발 도구: Visual Studio Code
- 버전 관리: Git
- 협업 플랫폼: GitHub
- 데이터 저장 형식: JSON
- 테스트 도구: unittest 및 수동 테스트

Python 표준 라이브러리를 사용하므로 별도의 외부 패키지를 설치할 필요가 없습니다.

## 5. 프로젝트 파일 구조

```text
student-schedule-manager/
├── main.py
├── schedule.py
├── deadline.py
├── storage.py
├── test_schedule.py
├── test_storage.py
├── .gitignore
└── README.md
```

| 파일명 | 설명 |
|---|---|
| main.py | 프로그램 실행 및 전체 기능 통합 |
| schedule.py | 일정 등록·수정·삭제·조회 |
| deadline.py | D-Day 계산 및 일정 정렬 |
| storage.py | 완료 처리 및 데이터 저장·불러오기 |
| test_schedule.py | 일정 관리 모듈 수동 테스트 |
| test_storage.py | 저장 관리 모듈 자동화 단위 테스트 |
| .gitignore | Git 추적 제외 파일 설정 |
| README.md | 프로젝트 소개 및 사용 방법 |

일정 저장 기능을 실행하면 schedules.json 파일이 자동으로 생성됩니다.

## 6. 공통 데이터 구조

모든 일정은 Python 딕셔너리 형태로 관리합니다.

```python
schedule = {
    "id": 1,
    "title": "Python Assignment",
    "type": "assignment",
    "due_date": "2026-12-01",
    "priority": "high",
    "completed": False
}
```

여러 일정은 schedules라는 리스트에 저장합니다.

### 6-1. 공통 데이터 규칙

| 항목 | 자료형 | 설명 |
|---|---|---|
| id | int | 일정별 고유 번호 |
| title | str | 과제 또는 시험 이름 |
| type | str | assignment(과제), exam(시험) |
| due_date | str | 마감일(YYYY-MM-DD) |
| priority | str | high(높음), medium(보통), low(낮음) |
| completed | bool | True(완료), False(미완료) |

## 7. 파일별 함수 구성

### 7-1. main.py

- main(): 프로그램 실행 및 메뉴 관리
- show_dday(schedules): 전체 일정의 D-Day 및 완료 상태 출력

### 7-2. schedule.py

- input_due_date(): 날짜 입력 및 유효성 검사
- add_schedule(schedules): 일정 등록
- edit_schedule(schedules): 일정 수정
- delete_schedule(schedules): 일정 삭제
- list_schedules(schedules): 일정 목록 조회

### 7-3. deadline.py

- calculate_dday(due_date): D-Day 계산
- sort_by_deadline(schedules): 마감일순 정렬
- sort_by_priority(schedules): 중요도순 정렬

### 7-4. storage.py

- mark_completed(schedules, schedule_id): 일정 완료 처리
- save_schedules(schedules): 일정 파일 저장
- load_schedules(): 저장된 일정 불러오기

## 8. 함수별 입력값 및 반환값 규칙

### 8-1. 공통 규칙

- 일정 목록은 schedules라는 리스트로 관리합니다.
- 일정 하나는 공통 데이터 형식의 딕셔너리로 저장합니다.
- 일정 등록·수정·삭제 함수는 내부에서 사용자 입력을 받습니다.
- 일정 목록을 변경하는 함수는 변경된 리스트를 반환합니다.
- 날짜는 YYYY-MM-DD 형식으로 통일합니다.

### 8-2. schedule.py

- add_schedule(schedules): 일정 입력 후 변경된 리스트 반환
- edit_schedule(schedules): 일정 수정 후 변경된 리스트 반환
- delete_schedule(schedules): 일정 삭제 후 변경된 리스트 반환
- list_schedules(schedules): 일정 목록 출력, 반환값 없음

### 8-3. deadline.py

- calculate_dday(due_date): 오늘 날짜를 기준으로 남은 일수를 정수로 반환
- sort_by_deadline(schedules): 마감일이 빠른 순서로 정렬한 새 리스트 반환
- sort_by_priority(schedules): high → medium → low 순서로 정렬한 새 리스트 반환

### 8-4. storage.py

- mark_completed(schedules, schedule_id): 해당 일정의 완료 상태를 True로 변경하고 리스트 반환
- save_schedules(schedules): schedules.json 파일에 저장, 반환값 없음
- load_schedules(): schedules.json 파일에서 일정 목록을 불러와 리스트로 반환

### 8-5. 예외 처리

- 잘못된 메뉴 번호를 입력하면 오류 메시지를 출력합니다.
- 존재하지 않는 일정 번호를 입력하면 오류 메시지를 출력합니다.
- 일정 번호에 문자를 입력하면 오류 메시지를 출력합니다.
- 잘못된 날짜, 일정 유형 및 중요도를 입력하면 다시 입력받습니다.
- 저장 파일이 없으면 빈 리스트를 반환합니다.
- 손상되거나 유효하지 않은 저장 데이터는 불러오지 않습니다.
- 정렬 함수는 원본 리스트를 변경하지 않고 정렬된 새 리스트를 반환합니다.

## 9. 프로그램 실행 방법

### 9-1. 저장소 복제

```bash
git clone https://github.com/josunyoung06-gif/student-schedule-manager.git
cd student-schedule-manager
```

### 9-2. 프로그램 실행

Windows 환경에서는 다음 명령어를 입력합니다.

```bash
py main.py
```

Python 실행 환경에 따라 다음 명령어도 사용할 수 있습니다.

```bash
python main.py
```

### 9-3. 실행 화면

```text
===== 대학생 과제 및 시험 일정 관리 =====
1. 일정 등록
2. 일정 수정
3. 일정 삭제
4. 일정 목록 조회
5. D-Day 확인
6. 마감일순 정렬
7. 중요도순 정렬
8. 일정 완료 처리
9. 일정 저장
10. 일정 불러오기
0. 종료

메뉴를 선택하세요:
```

사용자는 원하는 기능에 해당하는 메뉴 번호를 입력하여 프로그램을 이용할 수 있습니다.

### 9-4. D-Day 표시 방식

- 미래 일정: D-숫자
- 당일 일정: D-Day
- 마감일이 지난 일정: D+숫자

D-Day는 프로그램 실행 환경의 현재 날짜를 기준으로 계산합니다.

## 10. 데이터 저장 및 관리

일정 데이터는 JSON 형식의 schedules.json 파일에 저장됩니다.

- 메뉴 9번을 선택하면 현재 일정 목록이 저장됩니다.
- 메뉴 10번을 선택하면 저장된 일정 목록을 불러옵니다.
- 프로그램을 종료한 후에도 저장된 데이터를 다시 불러올 수 있습니다.
- 저장 과정에서 임시 파일을 활용하여 기존 데이터의 손상 가능성을 줄입니다.
- 사용자 일정 데이터 및 임시 파일은 .gitignore를 통해 Git 추적 대상에서 제외합니다.

현재 프로그램은 수동 저장 및 불러오기 방식으로 구현되어 있습니다. 따라서 프로그램 종료 전에 일정을 저장해야 하며, 불러오기 실행 시 현재 일정 목록이 저장된 데이터로 대체됩니다.

## 11. 테스트 및 검증

### 11-1. 통합 테스트

main.py를 실행하여 전체 기능의 정상 작동 여부를 검증하였습니다.

| 테스트 항목 | 결과 |
|---|---|
| 일정 등록 | PASS |
| 일정 수정 | PASS |
| 일정 삭제 | PASS |
| 일정 목록 조회 | PASS |
| D-Day 확인 | PASS |
| 마감일순 정렬 | PASS |
| 중요도순 정렬 | PASS |
| 일정 완료 처리 | PASS |
| 일정 저장 | PASS |
| 일정 불러오기 | PASS |
| 프로그램 종료 및 재실행 | PASS |

### 11-2. 추가 검증

| 테스트 항목 | 결과 |
|---|---|
| 잘못된 메뉴 번호 및 문자 입력 | PASS |
| 존재하지 않는 일정 번호 입력 | PASS |
| 일정 번호에 문자 입력 | PASS |
| 일정 등록 시 잘못된 유형 입력 | PASS |
| 일정 등록 시 잘못된 날짜 입력 | PASS |
| 일정 등록 시 잘못된 중요도 입력 | PASS |
| 미래·당일·지난 일정의 D-Day 계산 | PASS |
| high·medium·low 중요도 정렬 | PASS |
| 프로그램 재실행 후 저장 데이터 유지 | PASS |

### 11-3. 일정 관리 모듈 독립 테스트

```bash
py test_schedule.py
```

일정 등록, 조회, 수정, 삭제 기능을 순차적으로 실행하여 정상 작동 여부를 확인하였습니다.

테스트 결과: 4개 기능 모두 정상 작동

### 11-4. 저장 관리 모듈 자동화 단위 테스트

```bash
py -m unittest -v test_storage.py
```

완료 처리, 저장 및 불러오기, 데이터 유효성 검사, 저장 실패 시 기존 파일 보호 등을 검증하였습니다.

```text
Ran 17 tests in 0.034s

OK
```

- 전체 테스트: 17개
- 성공: 17개
- 실패: 0개
- 성공률: 100%

실행 시간은 테스트 환경에 따라 달라질 수 있습니다.

## 12. 개발 및 협업 규칙

- 공통 데이터 구조와 변수명을 동일하게 사용합니다.
- 함수명과 파일명은 임의로 변경하지 않습니다.
- 각자 담당한 파일을 중심으로 개발합니다.
- 모든 팀원은 본인의 GitHub 계정으로 commit을 남깁니다.
- 개발한 기능은 Pull Request를 통해 통합합니다.
- 오류나 수정 사항은 팀원들과 공유합니다.

## 13. 개발 진행 과정

1. 프로젝트 주제 선정 및 역할 분담
2. 공통 데이터 구조 및 함수 규칙 확정
3. 팀원별 기능 개발
4. GitHub Pull Request를 통한 코드 통합
5. main.py를 통한 전체 기능 연결
6. 통합 테스트 및 모듈별 독립 테스트
7. README 보완 및 최종 제출 준비

## 14. 향후 개선 방향

- 완료된 일정을 미완료 상태로 되돌리는 기능
- 일정 자동 저장 및 불러오기 기능
- 저장하지 않은 변경 사항에 대한 종료 및 불러오기 경고
- 일정 관리 모듈의 자동화 단위 테스트 확대
- 일정 검색 및 필터링 기능
