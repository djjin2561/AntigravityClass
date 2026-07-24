import random
import streamlit as st

# 페이지 구성 설정
st.set_page_config(
    page_title="1~100 숫자 맞추기 게임",
    page_icon="🎯",
    layout="centered"
)

# 커스텀 CSS 디자인 적용
st.markdown("""
    <style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.8rem;
    }
    .welcome-box {
        background-color: #f0f4f9;
        border-left: 5px solid #667eea;
        padding: 1.2rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
        color: #1a1a1a;
    }
    .welcome-box h3 {
        margin-top: 0;
        color: #333333;
    }
    .stButton > button {
        border-radius: 8px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# 세션 상태 초기화
if "target_number" not in st.session_state:
    st.session_state.target_number = random.randint(1, 100)
if "attempts" not in st.session_state:
    st.session_state.attempts = 0
if "best_score" not in st.session_state:
    st.session_state.best_score = None
if "guess_history" not in st.session_state:
    st.session_state.guess_history = []
if "game_over" not in st.session_state:
    st.session_state.game_over = False

def reset_game():
    st.session_state.target_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.guess_history = []
    st.session_state.game_over = False

# 타이틀 및 웰컴 메시지
st.markdown("<h1 class='main-title'>🎯 1부터 100 사이 숫자 맞추기 게임</h1>", unsafe_allow_html=True)

st.markdown("""
<div class="welcome-box">
    <h3>🌟 Welcome! 숫자 맞추기 게임에 오신 것을 환영합니다.</h3>
    <p>컴퓨터가 <b>1부터 100 사이</b>의 숫자를 하나 숨겨두었습니다.<br>
    🎯 <b>목표:</b> 가능한 <b>최소한의 시도 횟수</b>로 정답을 맞혀보세요!</p>
</div>
""", unsafe_allow_html=True)

# 현황 스코어 보드
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="현재 시도 횟수", value=f"{st.session_state.attempts}회")
with col2:
    best_disp = f"{st.session_state.best_score}회" if st.session_state.best_score is not None else "-"
    st.metric(label="🏆 세션 최고 기록", value=best_disp)
with col3:
    status_disp = "🎉 성공!" if st.session_state.game_over else "🎮 진행 중"
    st.metric(label="게임 상태", value=status_disp)

st.markdown("---")

# 게임 성공 시 UI
if st.session_state.game_over:
    st.balloons()
    st.success(f"🎉 **정답입니다!** 정답은 **{st.session_state.target_number}** 이었습니다! ({st.session_state.attempts}회 만에 성공)")
    
    if st.session_state.best_score == st.session_state.attempts:
        st.info(f"✨ **[NEW RECORD]** 이번 세션 최고 기록을 달성하셨습니다! ({st.session_state.best_score}회)")
    
    if st.button("🔄 다시 도전하기", type="primary", use_container_width=True):
        reset_game()
        st.rerun()

else:
    # 숫자 입력 폼
    with st.form(key="guess_form", clear_on_submit=True):
        col_input, col_submit = st.columns([3, 1])
        with col_input:
            user_guess = st.number_input(
                "숫자를 입력하세요 (1~100)",
                min_value=1,
                max_value=100,
                step=1,
                key="input_number"
            )
        with col_submit:
            st.markdown("<div style='margin-top: 28px;'></div>", unsafe_allow_html=True)
            submit_button = st.form_submit_button("입력 🚀", type="primary", use_container_width=True)

    if submit_button:
        st.session_state.attempts += 1
        guess = int(user_guess)
        target = st.session_state.target_number

        if guess < target:
            st.session_state.guess_history.append({
                "attempt": st.session_state.attempts,
                "guess": guess,
                "result": "📈 UP! 더 큰 숫자입니다."
            })
            st.warning(f"📈 **UP!** {guess}보다 더 큰 숫자입니다.")
        elif guess > target:
            st.session_state.guess_history.append({
                "attempt": st.session_state.attempts,
                "guess": guess,
                "result": "📉 DOWN! 더 작은 숫자입니다."
            })
            st.info(f"📉 **DOWN!** {guess}보다 더 작은 숫자입니다.")
        else:
            st.session_state.game_over = True
            st.session_state.guess_history.append({
                "attempt": st.session_state.attempts,
                "guess": guess,
                "result": "🎯 정답!"
            })
            if st.session_state.best_score is None or st.session_state.attempts < st.session_state.best_score:
                st.session_state.best_score = st.session_state.attempts
            st.rerun()

# 게임 리셋 & 시도 히스토리
col_reset, _ = st.columns([1, 2])
with col_reset:
    if st.button("❌ 게임 초기화", use_container_width=True):
        reset_game()
        st.rerun()

if st.session_state.guess_history:
    st.markdown("### 📜 시도 기록")
    for item in reversed(st.session_state.guess_history):
        st.write(f"**{item['attempt']}회차:** `{item['guess']}` ➡️ {item['result']}")
