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

초기 버전은 Python 표준 라이브러리만 사용했습니다. 표 표시를 추가한 버전에서는 **Rich 14.2.0**을 설치합니다. 조회와 정렬 결과를 열로 맞추고 중요도와 완료 상태를 색과 글자로 함께 구분합니다. 72열 미만에서는 같은 항목을 세로로 표시합니다.

- 표준 라이브러리(사용한 Python 버전에 포함) — datetime, json, os, pathlib, tempfile, copy. 테스트에는 unittest, io, contextlib 등도 사용합니다.
- 보완본 검증 환경 — Linux, CPython 3.14.6 및 3.12.14. 위의 Windows 환경은 초기 팀 기록입니다.
- 설치 시 함께 확인한 간접 의존성은 markdown-it-py 4.3.0, mdurl 0.1.2, Pygments 2.21.0입니다. requirements.txt는 직접 사용하는 Rich 버전만 고정합니다.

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
| requirements.txt | Rich 버전 지정 |
| docs/ | 실행 화면 PNG 4장 |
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

이미 소스 폴더가 있다면 9-2부터 진행합니다. 복제 시에는 아래 명령으로 받은 버전에 requirements.txt가 있는지 확인하세요. 보완 브랜치가 병합되기 전의 기본 브랜치에는 이 변경이 없습니다.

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

설치를 마친 환경에서는 기존 `python main.py`도 사용할 수 있습니다. Windows에서는 같은 환경을 선택한 `py main.py`도 가능합니다. Rich를 찾지 못하면 실행에 쓰는 Python으로 설치했는지 `python -m pip show rich`로 확인합니다. 한글 글꼴이 있는 Windows Terminal을 권장합니다. 색이 없어도 중요도와 상태는 문자로 읽을 수 있습니다.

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

### 9-5. 실제 실행 예시

2026-12-12에 가상 일정을 입력해 Linux의 Python 3.14.6 프로그램을 실행했습니다. 실제 터미널 입출력을 xterm.js 화면에서 캡처했습니다. 날짜에 따라 D-Day 숫자는 달라집니다.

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
- 사용자 일정 데이터 및 임시 파일은 .gitignore를 통해 Git 추적 대상에서 제외합니다.

실행 시 storage.py 옆의 schedules.json을 읽습니다. 파일이 없으면 빈 목록에서 시작합니다. **자동 저장은 하지 않습니다.** 변경을 남기려면 종료 전에 9번을 누르고 저장 성공을 확인하세요.

- 미저장 변경이 있는 상태에서 10번이나 0번을 선택하면 확인합니다. y 또는 Y만 폐기 동의로 처리합니다. Enter로 취소한 뒤 9번으로 저장할 수 있습니다.
- 10번으로 불러올 파일이 없거나 손상된 경우 현재 목록을 유지합니다. 시작부터 파일을 읽을 수 없거나 데이터가 유효하지 않으면 원본을 덮어쓰지 않도록 종료합니다. 파일을 복사해 보관한 뒤 UTF-8 JSON 형식과 필수 항목을 확인하세요.
- 목록을 모두 지운 뒤 저장하려면 추가 확인이 필요합니다. 저장 직전에 다른 내용이 발견되면 중단합니다. 이때 현재 내용을 따로 기록하고 외부 파일을 확인한 후 불러오기 여부를 정하세요. 여러 창에서 동시에 수정하지 마세요.
- 강제 종료나 입력 중단은 미저장 변경을 잃을 수 있습니다. 임시 파일 교체는 영구 백업을 만들지 않습니다.

## 11. 테스트 및 검증

### 보완본 확인 방법

활성화한 가상환경에서 실행합니다. 자동 검사는 실제 일정 파일과 분리된 임시 파일을 사용합니다.

```sh
python -m unittest -v test_storage
python -m unittest discover -v
python test_schedule.py
```

보완본에서 기존 저장 모듈 17건과 메뉴 보호 7건을 합친 24건이 Linux의 Python 3.12.14 및 3.14.6에서 통과했습니다. 마지막 명령은 직접 입력하는 수동 검사입니다. 아래 11-1부터 11-4는 기존 팀의 통합 및 모듈 검증 기록입니다.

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
- 일정 자동 저장 옵션과 백업 복구 기능
- 일정 관리 모듈의 자동화 단위 테스트 확대
- 일정 검색 및 필터링 기능

<a id="sources"></a>

## 15. 참고자료

- [Rich 14.2.0 배포 정보](https://pypi.org/project/rich/14.2.0/)와 [공식 저장소](https://github.com/Textualize/rich)에서 설치 버전과 Windows 지원 범위를 확인했습니다. [공식 표 예제](https://rich.readthedocs.io/en/stable/tables.html)의 Table, add_column, add_row 사용법을 일정 목록에 적용했습니다. Rich의 MIT 라이선스는 해당 라이브러리에 적용됩니다.
- [Python copy 문서](https://docs.python.org/3/library/copy.html)와 [JSON 문서](https://docs.python.org/3/library/json.html)를 참고해 마지막 저장 상태와 현재 목록을 구분하고 비유한 숫자 처리를 점검했습니다.
- 기준 소스와 저장 기능 변경 이력은 [팀 통합 커밋 84ac36d](https://github.com/josunyoung06-gif/student-schedule-manager/tree/84ac36df1b6968e25424c70e2168011e217bc69a)와 [PR #1](https://github.com/josunyoung06-gif/student-schedule-manager/pull/1)에서 확인할 수 있습니다.
- 실행 화면은 [xterm.js](https://github.com/xtermjs/xterm.js) 터미널에서 캡처했습니다. 프로그램 실행 시 별도로 설치할 필요는 없습니다.
- 생성형 AI(ChatGPT, Codex): 코드 구현 및 개선 등에 활용.
