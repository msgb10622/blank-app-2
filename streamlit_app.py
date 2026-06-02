import streamlit as st

# 1. 웹 브라우저 탭의 제목과 아이콘 설정
st.set_page_config(page_title="영화관 세트 메뉴 추천기", page_icon="🍿")

# 2. 웹 앱 상단 타이틀 구성
st.title("🍿 영화관 세트 메뉴 조합기")
st.write("가능한 팝콘과 음료의 모든 세트 메뉴 조합을 확인해보세요!")
st.markdown("---")  # 구분선

# 3. 원본 데이터 배열 (오타 수정 및 중복 글자 정리)
popcorn_options = ["일반", "카라멜", "어니언"]
drink_options = ["생수", "탄산음료"]

st.subheader("🎬 추천 세트 메뉴 리스트")

# 4. 원본 코드의 이중 for문 구조를 그대로 유지
for popcorn in popcorn_options:
    for drink in drink_options:
        # st.write를 통해 웹 화면에 텍스트를 출력합니다.
        st.write(f"✨ **세트 메뉴**: {popcorn} 팝콘, {drink}")

st.markdown("---")
st.success("🎉 모든 조합이 성공적으로 생성되었습니다!")
