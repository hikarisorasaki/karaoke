# 일본곡 노래방 번호 검색 웹 초안

일본곡 노래방 번호(TJ/금영)를 검색하는 웹사이트 초안입니다.
각 곡마다 **한국어 제목 2개**(`title_kr_1`, `title_kr_2`)를 저장해서 번역/표기 흔들림을 줄였습니다.

## 실행

```bash
python3 -m pip install flask
python3 app.py
```

브라우저에서 `http://127.0.0.1:5000` 접속 후 검색하세요.

## CSV 스키마

- `title`: 원제
- `title_kr_1`: 한국어 제목 1
- `title_kr_2`: 한국어 제목 2
- `artist`
- `language`
- `tags`
- `tj_number`
- `kumyoung_number`
