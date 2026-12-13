# 대학생 과제 및 시험 일정 관리 프로그램

## 1. 프로젝트 소개

대학생들이 과제와 시험 일정을 효율적으로 관리할 수 있도록 돕는 Python 기반 일정 관리 프로그램입니다.

사용자는 일정 등록, 수정, 삭제 및 조회 기능을 통해 학업 일정을 관리할 수 있으며, D-Day 계산과 마감일 및 중요도에 따른 정렬 기능을 활용하여 일정의 우선순위를 확인할 수 있습니다.

[설치와 실행](#run) · [실제 실행 화면](#demo) · [저장 시 주의사항](#data) · [참고자료](#sources)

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

### 팀장 (@josunyoung06-gif): main.py
- 프로그램 실행 메뉴 구현
- 전체 기능 연결 및 통합
- 통합 테스트 진행
- GitHub 관리 및 README 작성

### 팀원 1 (@sinyerim): schedule.py
- 일정 등록·수정·삭제·조회 기능 구현
- 일정 입력값 유효성 검사
- 일정 관리 모듈 독립 테스트

### 팀원 2 (@songhh7297): deadline.py
- D-Day 계산 기능 구현
- 마감일순 정렬 기능 구현
- 중요도순 정렬 기능 구현

### 팀원 3 (@Brighten-Help): storage.py
- 일정 완료 처리 기능 구현
- 일정 저장 및 불러오기 기능 구현
- 저장 데이터 유효성 검사 및 예외 처리
- 저장 관리 모듈 자동화 단위 테스트

## 4. 개발 환경

- 개발 언어: Python 3
- 검증 환경: Windows CPython 3.14.7, Linux CPython 3.12.14 및 3.14.6
- 개발 도구: Visual Studio Code
- 버전 관리: Git
- 협업 플랫폼: GitHub
- 데이터 저장 형식: JSON
- 테스트 도구: unittest 및 수동 테스트

**Rich 14.2.0**을 사용하여 터미널에 일정 목록을 표 형태로 출력합니다. 조회와 정렬 결과를 열로 맞추고 중요도와 완료 상태를 색과 글자로 함께 구분합니다. 72열 미만이거나 번호와 이름이 표 너비를 넘으면 같은 항목을 세로로 표시합니다. 목록과 D-Day에서는 탭과 줄바꿈 등을 `\t`, `\n`처럼 표시합니다. 출력할 수 없는 문자는 이스케이프 표기로 보일 수 있습니다. 실제 탭은 `\t`, 문자 그대로의 역슬래시와 t는 `\\t`로 구별합니다. 저장된 제목은 바뀌지 않습니다.

- 표준 라이브러리(사용한 Python 버전에 포함) — datetime, json, os, pathlib, tempfile, copy, sys, decimal, contextlib 및 운영체제별 msvcrt 또는 fcntl. 테스트에는 unittest, io, contextlib 등도 사용합니다.
- 검증 환경의 간접 의존성: markdown-it-py 4.3.0, mdurl 0.1.2, Pygments 2.21.0. `requirements.txt`는 직접 사용하는 Rich 버전만 고정합니다.

## 5. 프로젝트 파일 구조

```text
student-schedule-manager/
├── main.py
├── schedule.py
├── deadline.py
├── storage.py
├── test_schedule.py
├── test_storage.py
├── test_cli.py
├── test_regression.py
├── test_v6.py
├── requirements.txt
├── docs/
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
| test_cli.py | 저장·불러오기·종료 시 데이터 보호 검사 |
| test_regression.py | 파일 변경, 입력과 표시, 동시 저장 등 회귀 검사 |
| test_v6.py | 저장 데이터, 숫자 경계, 입력 중단 및 표시 회귀 검사 |
| requirements.txt | Rich 버전 지정 |
| docs/ | 실행 화면 PNG 4장 |
| .gitignore | Git 추적 제외 파일 설정 |
| README.md | 프로젝트 소개 및 사용 방법 |

처음 저장하면 schedules.json이 생성됩니다. 같은 폴더의 .schedules.lock은 저장할 때 쓰는 잠금 파일입니다. 프로그램 종료 후 남아 있는 것이 정상이며 Git 추적에서 제외됩니다. 실행 중 삭제하지 마세요.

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
| title | str | 과제 또는 시험 이름입니다. 등록·수정할 때 공백 이외의 문자가 필요합니다. 기존 파일의 빈 이름도 불러와 수정할 수 있습니다. |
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
- read_saved_file(): 파일이 없으면 FileNotFoundError를 전달해 수동 불러오기에서 빈 목록과 구분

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

<a id="run"></a>

## 9. 프로그램 실행 방법

### 9-1. 저장소 복제

이미 소스 폴더가 있다면 9-2부터 진행합니다. 복제 후 프로젝트 폴더에 requirements.txt가 있는지 확인하세요.

```bash
git clone https://github.com/josunyoung06-gif/student-schedule-manager.git
cd student-schedule-manager
```

### 9-2. 설치와 실행

프로젝트 폴더에서 Python 3.12 또는 3.14와 가상환경 사용을 권장합니다. 아래 Windows CMD 예시에서는 3.14를 사용합니다. 3.12가 설치되어 있다면 첫 명령만 `py -3.12 -m venv .venv`로 바꿉니다.

```bat
py -3.14 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m pip check
python -X utf8 main.py
```

Linux와 macOS에서는 다음 명령으로 실행할 수 있습니다.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python -X utf8 main.py
```

설치 후에는 `python main.py`로도 실행할 수 있습니다. Windows에서는 같은 환경을 선택한 `py main.py`도 가능합니다. Rich를 찾지 못하면 실행에 쓰는 Python으로 설치했는지 `python -m pip show rich`로 확인합니다. 한글 글꼴이 있는 Windows Terminal을 권장합니다. 색이 없어도 중요도와 상태는 문자로 읽을 수 있습니다.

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

<a id="demo"></a>

### 9-5. 실행 예시

아래는 Linux(Python 3.14.6) 환경에서 예시 데이터를 사용한 실제 실행 화면입니다. 이전 버전에서 캡처한 화면으로, 현재 버전과 일부 표시가 다를 수 있습니다. D-Day는 실행 날짜에 따라 달라집니다.

**① 등록과 조회** — 1번으로 실습 보고서를 추가한 뒤 4번을 누릅니다.

![일정 3건의 번호, 유형, 마감일, 중요도, 완료 상태](docs/01-list.png)

**② 중요도순 정렬과 D-Day** — 7번으로 정렬한 뒤 5번을 누릅니다. 가장 중요한 시험이 먼저 나옵니다. 마감이 더 빠른 보고서는 D-1입니다.

![중요도 내림차순 목록과 남은 일수](docs/02-priority.png)

**③ 완료·저장·불러오기** — 8번에서 일정 번호 2를 완료하고 9번과 10번을 차례로 선택합니다. 정렬 뒤에도 번호 2의 완료 상태가 유지됩니다.

![저장과 불러오기 후 통계학 기말시험 완료 확인](docs/03-reload.png)

**④ 미저장 변경 보호** — 3번 일정도 완료한 뒤 저장하지 않고 10번을 누른 화면입니다. Enter를 누르면 현재 변경을 유지합니다.

![미저장 변경을 버릴지 묻는 확인 메시지](docs/04-guard.png)

<a id="data"></a>

## 10. 데이터 저장 및 관리

일정 데이터는 JSON 형식의 schedules.json 파일에 저장됩니다.

- 메뉴 9번을 선택하면 현재 일정 목록이 저장됩니다.
- 메뉴 10번을 선택하면 저장된 일정 목록을 불러옵니다.
- 프로그램을 종료한 후에도 저장된 데이터를 다시 불러올 수 있습니다.
- 저장 과정에서 임시 파일을 활용하여 기존 데이터의 손상 가능성을 줄입니다.
- 사용자 일정 데이터, 잠금 파일 및 임시 파일은 .gitignore를 통해 Git 추적 대상에서 제외합니다.

실행 시 storage.py 옆의 schedules.json을 읽습니다. 파일이 없으면 빈 목록에서 시작합니다. **자동 저장은 하지 않습니다.** 변경을 남기려면 종료 전에 9번을 누르고 저장 성공을 확인하세요.

- 미저장 변경이 있는 상태에서 10번이나 0번을 선택하면 확인합니다. y 또는 Y만 폐기 동의로 처리합니다. Enter로 취소한 뒤 9번으로 저장할 수 있습니다.
- 10번으로 불러올 파일이 없거나 손상된 경우 현재 목록을 유지합니다. 시작부터 파일을 읽을 수 없거나 데이터가 유효하지 않으면 원본을 덮어쓰지 않도록 종료합니다. 파일을 복사해 보관한 뒤 UTF-8 JSON 형식과 필수 항목을 확인하세요.
- 목록을 모두 지운 뒤 저장하려면 추가 확인이 필요합니다. 저장 직전에 파일 내용이 마지막으로 읽거나 저장한 일정과 다르면 중단합니다. 이때 현재 내용을 따로 기록하고 외부 파일을 확인한 후 불러오기 여부를 정하세요. 키 순서와 들여쓰기는 무시하지만 추가 필드의 정수·실수·불리언과 파일의 유무는 구별합니다.
- 9번 메뉴는 마지막 확인부터 파일 교체까지 잠금을 사용합니다. 잠금을 얻지 못하면 저장하지 않고 현재 목록을 유지합니다. 다른 창의 저장이 끝났는지 확인한 뒤 다시 시도하세요. 10번은 읽은 시점의 목록을 보여 줍니다. 다른 프로그램이나 구버전의 쓰기는 막지 못하므로 한 창에서만 수정하세요.
- 10번에서 변경을 버리겠다고 답하면 파일을 다시 읽습니다. JSON 키가 중복되거나 프로그램이 처리하기 어려울 정도로 깊게 중첩된 파일은 원본을 보존하고 오류를 알립니다.
- 저장 함수에는 문자열 키를 가진 딕셔너리, 리스트, 문자열, 정수, 유한한 실수, 불리언, None으로 구성한 일정만 전달하세요. 숫자 키와 튜플 등은 변환 과정에서 값이나 자료형이 바뀔 수 있어 거부합니다.
- 실수를 읽고 다시 쓸 때 원래 십진수 값이 달라지면 읽기를 중단하고 파일을 보존합니다. 예를 들어 0.10은 허용하지만 1.00000000000000001과 1e-999는 거부합니다. 정밀한 추가 정보가 필요하면 원본을 백업하고 해당 수치를 문자열로 보관하세요.
- 가장 큰 일정 번호에 1을 더한 값이 현재 Python의 정수 자릿수 한도를 넘으면 신규 등록을 중단합니다. 기존 번호는 그대로 유지됩니다.
- 강제 종료나 입력 중단은 미저장 변경을 잃을 수 있습니다. 임시 파일 교체는 영구 백업을 만들지 않습니다.

## 11. 테스트 및 검증

### 테스트 실행 방법

활성화한 가상환경에서 실행합니다. 자동 검사는 실제 일정 파일과 분리된 임시 파일을 사용합니다.

```sh
python -m unittest -v test_storage
python -m unittest discover -v
python test_schedule.py
```

첫 번째 명령은 저장 모듈의 단위 테스트 17개를 실행합니다. 두 번째 명령은 전체 자동화 테스트 63개를 실행하며, 마지막 명령은 일정 관리 모듈의 수동 테스트를 실행합니다.

| 자동화 테스트 | 테스트 수 |
|---|---:|
| 저장 모듈 (`test_storage.py`) | 17 |
| 메뉴 및 데이터 보호 (`test_cli.py`) | 7 |
| 회귀 테스트 (`test_regression.py`) | 26 |
| 데이터 및 숫자 경계·입력·출력 (`test_v6.py`) | 13 |
| **합계** | **63** |

| 검증 환경 | 자동화 테스트 결과 |
|---|---|
| Windows · Python 3.14.7 · Rich 14.2.0 | 63/63 PASS |
| Linux · Python 3.12.14 · Rich 14.2.0 | 63/63 PASS |
| Linux · Python 3.14.6 · Rich 14.2.0 | 63/63 PASS |

Windows에서 `python main.py`로 전체 메뉴(0~10), 한글 입력 및 출력, 저장 후 재실행, 미저장 변경 보호, 외부 변경 감지 및 저장 잠금 동작도 검증했습니다.

다음은 프로젝트 개발 과정에서 수행한 통합 및 모듈별 테스트 기록입니다.

### 11-1. 통합 테스트

`main.py`를 통한 메뉴별 통합 테스트 결과입니다.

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

### 11-2. 입력 검증 및 데이터 유지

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

일정 등록·조회·수정·삭제를 순차적으로 실행하는 수동 테스트입니다. 네 기능 모두 정상 작동을 확인했습니다.

### 11-4. 저장 관리 모듈 자동화 단위 테스트

```bash
py -m unittest -v test_storage.py
```

완료 처리, 저장 및 불러오기, 데이터 유효성 검사, 저장 실패 시 기존 파일 보호를 검사합니다.

```text
Ran 17 tests in 0.034s

OK
```

저장 모듈 테스트 결과: 17/17 PASS (전체 자동화 테스트 63개에 포함).

실행 시간은 테스트 환경에 따라 달라질 수 있습니다.

## 12. 개발 및 협업 규칙

- 공통 데이터 구조와 변수명을 동일하게 사용합니다.
- 함수명과 파일명은 임의로 변경하지 않습니다.
- 모듈별 역할과 공통 인터페이스를 유지합니다.
- 변경사항은 작성자 계정으로 커밋합니다.
- 코드 변경은 Pull Request를 통해 검토하고 통합합니다.
- 오류와 변경사항은 프로젝트 구성원 간에 공유합니다.

## 13. 개발 과정

1. 프로젝트 주제 선정 및 역할 분담
2. 공통 데이터 구조 및 함수 규칙 확정
3. 팀원별 기능 개발
4. GitHub Pull Request를 통한 코드 통합
5. main.py를 통한 전체 기능 연결
6. 통합 테스트 및 모듈별 독립 테스트
7. 프로젝트 문서화 및 품질 검증

## 14. 향후 개선 방향

- 완료된 일정을 미완료 상태로 되돌리는 기능
- 일정 자동 저장 옵션과 백업 복구 기능
- 일정 관리 모듈의 자동화 단위 테스트 확대
- 일정 검색 및 필터링 기능

<a id="sources"></a>

## 15. 참고자료

- [Rich 14.2.0 배포 정보](https://pypi.org/project/rich/14.2.0/), [공식 저장소](https://github.com/Textualize/rich), [공식 표 예제](https://rich.readthedocs.io/en/stable/tables.html) — 설치 버전, Windows 지원 및 `Table`, `add_column`, `add_row` 사용법. Rich의 MIT 라이선스는 해당 라이브러리에 적용됩니다.
- [Python copy 문서](https://docs.python.org/3/library/copy.html), [JSON 문서](https://docs.python.org/3/library/json.html) — 저장 상태의 복사 및 비교, 비유한 숫자 처리.
- [팀 통합 커밋 84ac36d](https://github.com/josunyoung06-gif/student-schedule-manager/tree/84ac36df1b6968e25424c70e2168011e217bc69a), [PR #1](https://github.com/josunyoung06-gif/student-schedule-manager/pull/1) — 초기 통합 및 저장 기능 변경 이력.
- 실행 화면은 [xterm.js](https://github.com/xtermjs/xterm.js) 터미널에서 캡처했습니다. 프로그램 실행 시 별도로 설치할 필요는 없습니다.
- [JSON 직렬화](https://docs.python.org/3.14/library/json.html#json.dumps), [Windows 잠금](https://docs.python.org/3.14/library/msvcrt.html#msvcrt.locking), [Unix 잠금](https://docs.python.org/3.14/library/fcntl.html#fcntl.flock) — 저장 전 비교 및 파일 잠금.
- [JSON 숫자 읽기](https://docs.python.org/3.14/library/json.html#json.load), [Decimal](https://docs.python.org/3.14/library/decimal.html#decimal.Decimal), [정수 자릿수 제한](https://docs.python.org/3.14/library/sys.html#sys.get_int_max_str_digits) — 숫자 정밀도 및 처리 범위.
- 생성형 AI(ChatGPT, Codex): 코드 구현 및 개선 등에 활용.
