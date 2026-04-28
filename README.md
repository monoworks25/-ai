# 개미AI 투자 분석

개미 투자자를 위한 AI 기반 주식 분석 플랫폼

## ✨ 기능

- 📊 실시간 주가 차트
- 📈 트렌드 분석 (이동평균)
- 🧠 AI 투자 조언
- 🎯 자동 매매 전략 (진입가, 익절가, 손절가)
- 📰 관련 뉴스 자동 수집

## 🚀 빠른 시작

### 로컬 실행
```bash
# 의존성 설치
pip install -r requirements.txt

# API 키 설정 (.streamlit/secrets.toml)
news_api_key = "YOUR_KEY"

# 앱 실행
streamlit run app.py
```

### 클라우드 배포
배포 가이드는 [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) 참고

## 📋 요구사항

- Python 3.9+
- NewsAPI 키 (https://newsapi.org)
- Streamlit >= 1.28.0

## 📖 문서

- [배포 가이드](DEPLOYMENT_GUIDE.md)
- [GitHub Actions 워크플로](.github/workflows/)

## ⚖️ 라이선스

MIT License

---

**주의**: 이 도구는 교육 목적용입니다. 투자 결정은 전문가 조언을 받으세요. 🎓
