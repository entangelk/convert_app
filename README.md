# CSV 인코딩 컨버터

한글이 깨지는 CSV 파일을 UTF-8로 변환하는 GUI 애플리케이션입니다.

## 주요 기능

- 🔍 **자동 인코딩 감지**: chardet 라이브러리를 이용한 인코딩 자동 감지
- 👀 **실시간 미리보기**: 선택한 인코딩으로 파일을 미리보기
- 🔄 **간편한 변환**: UTF-8로 쉽게 변환 및 저장
- 🎨 **직관적인 GUI**: tkinter 기반의 사용하기 쉬운 인터페이스

## 지원 인코딩

- UTF-8
- CP949 (Windows 한글)
- EUC-KR
- Latin1
- UTF-16 (LE/BE)

## 설치 방법

### 필수 요구사항

- Python 3.7 이상

### 패키지 설치

```bash
pip install -r requirements.txt
```

## 사용 방법

### 실행 파일(exe) 사용

1. [Releases](../../releases) 페이지에서 최신 버전의 exe 파일 다운로드
2. 다운로드한 exe 파일 실행
3. "파일 선택" 버튼을 클릭하여 CSV 파일 선택
4. 자동으로 감지된 인코딩 확인 또는 드롭다운에서 다른 인코딩 선택
5. 미리보기에서 한글이 제대로 표시되는지 확인
6. "변환 저장" 버튼을 클릭하여 UTF-8로 변환된 파일 저장

### Python으로 직접 실행

```bash
python csv_converter.py
```

## 빌드 방법

직접 exe 파일을 빌드하려면:

```bash
# 패키지 설치
pip install -r requirements.txt

# PyInstaller로 빌드
pyinstaller --onefile --windowed --name "CSV변환기" csv_converter.py
```

빌드된 exe 파일은 `dist/` 폴더에 생성됩니다.

## Windows Defender 경고 안내

실행 파일(exe)로 빌드하여 실행할 경우, Windows Defender가 "알 수 없는 게시자" 경고를 표시할 수 있습니다. 이는 코드 서명 인증서가 없는 프로그램에서 흔히 발생하는 현상으로, **악성 코드가 아닙니다**.

- 소스 코드가 완전히 공개되어 있어 누구나 확인 가능합니다
- 경고 창에서 "자세한 정보" → "실행" 버튼을 클릭하면 실행됩니다
- 또는 Python으로 직접 실행하시면 경고가 발생하지 않습니다

## 개발자 정보

개발: 박요한
Contact: dyrkd12@naver.com

## 라이선스

MIT License

## 스크린샷

![CSV 컨버터 실행 화면](assets/screenshot.png)
