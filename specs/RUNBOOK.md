# RUNBOOK

## 1) 설치
```bash
git clone <REPO_URL>
cd tetris-game-template
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 2) 실행
```bash
python -m src.main
python -m src.main --name Tetris
python -m src.main --play
```

`--play` 조작키:
- `a`: 왼쪽
- `d`: 오른쪽
- `s`: 아래로 한 칸 추가 이동
- `w`: 회전
- `q`: 종료
- `Enter`: 대기(자연 낙하만 진행)

## 3) 테스트
```bash
pytest -q
```

## 4) 환경변수(.env) 예시
프로젝트 루트에 `.env` 파일 생성:
```env
APP_ENV=local
TETRIS_FPS=60
```
로드 예시:
```python
from dotenv import load_dotenv

load_dotenv()
```

## 5) 트러블슈팅
- `ModuleNotFoundError`: 프로젝트 루트에서 실행하는지 확인.
- `pytest` 미인식: `.venv` 활성화 후 `pip install -r requirements.txt` 재실행.
- Python 버전 이슈: `python --version` 확인 후 `.venv` 재생성.
- `.env` 미적용: 파일명/위치 확인 후 셸 세션 재시작.
