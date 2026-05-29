import streamlit as st

# 1. 앱 제목 및 설정
st.set_page_config(page_title="디지털 자판기", page_icon="🥤", layout="centered")
st.title("🥤 스트림릿 미니 자판기")
st.markdown("원하는 음료를 고르고 돈을 넣어주세요!")

# 2. 세션 상태(Session State) 초기화
if "balance" not in st.session_state:
    st.session_state.balance = 0

if "inventory" not in st.session_state:
    st.session_state.inventory = {
        "콜라 🥤": {"price": 1200, "stock": 5},
        "사이다 🍏": {"price": 1100, "stock": 3},
        "캔커피 ☕": {"price": 900, "stock": 7},
        "생수 💧": {"price": 600, "stock": 10},
    }

# 3. 사이드바: 돈 넣기 기능
st.sidebar.header("🪙 금액 투입구")
insert_money = st.sidebar.radio("투입할 금액을 선택하세요", [500, 1000, 5000])

if st.sidebar.button("현금 투입"):
    st.session_state.balance += insert_money
    st.sidebar.success(f"{insert_money}원이 투입되었습니다!")

# 반환 버튼
if st.sidebar.button("잔돈 반환 💸"):
    if st.session_state.balance > 0:
        st.sidebar.info(f"잔돈 {st.session_state.balance}원이 반환되었습니다.")
        st.session_state.balance = 0
    else:
        st.sidebar.warning("반환할 잔돈이 없습니다.")

# 에러 원인이었던 부분을 st.divider()로 수정했습니다.
st.divider()

# 4. 메인 화면: 현재 잔액 표시
st.metric(label="현재 투입 금액 (잔액)", value=f"{st.session_state.balance} 원")

st.divider()

# 5. 메인 화면: 상품 목록 및 구매 안내
st.subheader("🛒 판매 상품 목록")

# 상품들을 보기 좋게 컬럼(구역)으로 나눕니다.
cols = st.columns(4)

for i, (item_name, info) in enumerate(st.session_state.inventory.items()):
    with cols[i]:
        st.markdown(f"**{item_name}**")
        st.write(f"가격: {info['price']}원")
        st.write(f"재고: {info['stock']}개")
        
        # 품절 여부 확인 후 버튼 활성화/비활성화
        if info['stock'] > 0:
            if st.button(f"구매", key=item_name):
                # 잔액 부족 확인
                if st.session_state.balance >= info['price']:
                    st.session_state.balance -= info['price']
                    st.session_state.inventory[item_name]['stock'] -= 1
                    st.success(f"🎉 {item_name} 구매 완료!")
                    st.rerun() # 화면 새로고침하여 잔액과 재고 즉시 반영
                else:
                    st.error("금액이 부족합니다!")
        else:
            st.button("품절", key=item_name, disabled=True)

st.divider()
st.caption("Streamlit으로 만든 간단한 자판기 시뮬레이터입니다.")