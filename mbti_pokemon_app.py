import streamlit as st

# MBTI 데이터 설정
mbti_data = {
    "INTJ": {"pokemon": "메타그로스", "jobs": ["전략 기획가", "시스템 설계자", "데이터 분석가"], "effect": "balloons"},
    "INTP": {"pokemon": "후딘", "jobs": ["연구원", "소프트웨어 개발자", "철학자"], "effect": "snow"},
    "ENTJ": {"pokemon": "한카리아스", "jobs": ["경영자", "정치인", "프로젝트 매니저"], "effect": "balloons"},
    "ENTP": {"pokemon": "로토무", "jobs": ["발명가", "마케팅 전문가", "기업가"], "effect": "snow"},
    "INFJ": {"pokemon": "나인테일", "jobs": ["상담가", "작가", "사회 운동가"], "effect": "balloons"},
    "INFP": {"pokemon": "가디안", "jobs": ["예술가", "심리 치료사", "작가"], "effect": "snow"},
    "ENFJ": {"pokemon": "피카츄", "jobs": ["교육자", "인사 담당자", "홍보 전문가"], "effect": "balloons"},
    "ENFP": {"pokemon": "토게피", "jobs": ["기획자", "여행가", "배우"], "effect": "snow"},
    "ISTJ": {"pokemon": "보스로라", "jobs": ["회계사", "공무원", "데이터 관리자"], "effect": "balloons"},
    "ISFJ": {"pokemon": "럭키", "jobs": ["간호사", "교사", "사회 복지사"], "effect": "snow"},
    "ESTJ": {"pokemon": "가디", "jobs": ["관리자", "군인", "법률가"], "effect": "balloons"},
    "ESFJ": {"pokemon": "푸린", "jobs": ["이벤트 플래너", "고객 서비스", "의료 보조"], "effect": "snow"},
    "ISTP": {"pokemon": "루카리오", "jobs": ["기술자", "엔지니어", "운동선수"], "effect": "balloons"},
    "ISFP": {"pokemon": "이브이", "jobs": ["디자이너", "음악가", "요리사"], "effect": "snow"},
    "ESTP": {"pokemon": "리자몽", "jobs": ["소방관", "영업사원", "스턴트맨"], "effect": "balloons"},
    "ESFP": {"pokemon": "메타몽", "jobs": ["연예인", "이벤트 기획자", "여행 가이드"], "effect": "snow"},
}

# 웹앱 UI
st.set_page_config(page_title="MBTI 포켓몬 직업 추천", page_icon="✨")

st.title("🔮 MBTI 맞춤 포켓몬 & 직업 탐색기")
st.subheader("당신의 성격과 가장 잘 어울리는 조합을 찾아보세요!")

# 사용자 선택
selected_mbti = st.selectbox("당신의 MBTI를 선택해주세요:", list(mbti_data.keys()))

if st.button("결과 확인하기 🚀"):
    info = mbti_data[selected_mbti]
    
    # 효과 적용
    if info["effect"] == "balloons":
        st.balloons()
    else:
        st.snow()
    
    st.divider()
    
    # 결과 출력
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.write(f"### 🐾 파트너 포켓몬")
        st.info(f"**{info['pokemon']}** (이)가 당신을 기다려요!")
    
    with col2:
        st.write(f"### 💼 추천 직업 3가지")
        for i, job in enumerate(info["jobs"], 1):
            st.success(f"{i}. {job}")
            
    st.write("---")
    st.caption("오늘도 당신만의 멋진 하루를 보내세요! ✨")

# 사이드바 정보
st.sidebar.info("💡 MBTI 선택 후 버튼을 눌러보세요!")
