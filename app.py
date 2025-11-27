import random
import streamlit as st

# -------------------------
# Quick Sort 함수
# -------------------------
def quick_sort(a, key=lambda x: x):
    n = len(a)
    if n <= 1:
        return a

    pivot = a[-1]
    g1 = []
    g2 = []

    for i in range(0, n - 1):
        if key(a[i]) < key(pivot):
            g1.append(a[i])
        else:
            g2.append(a[i])

    return quick_sort(g1, key) + [pivot] + quick_sort(g2, key)


# 상품 데이터 생성 (이름 + 가격 + 태그 + 이미지 URL)
def init_products():
    names = [
        "무선 이어폰", "기계식 키보드", "게이밍 마우스", "27인치 모니터",
        "스마트워치", "스피커", "헤드셋", "노트북", "USB 메모리", "태블릿"
    ]
    tags = ["무료배송", "오늘 출발", "인기 상품", "한정 할인", "특가", "리뷰많음"]

    # 전자제품 전용 이미지 URL 매핑
    product_images = {
        "무선 이어폰": "https://1801889e95b1f9bf.kinxzone.com/webfile/product/14/14397/2m6sj66s13i6.jpg",
        "기계식 키보드": "https://cdn2.unrealengine.com/mechanical-keyboard-diagonal-4080x2295-d50ff434f19c.jpg",
        "게이밍 마우스": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR-Cq5zxiSWj96Olzh2hGlpr2gXytKH3lnMzQ&s",
        "27인치 모니터": "https://godomall.speedycdn.net/d16e73941144b30a20de95a5424ec12b/goods/1000000013/image/magnify/1000000013_magnify_046.jpg",
        "스마트워치": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRYn8feMf7RhEoMf9g4ojakMz503O3F8S3CMA&s",
        "스피커": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQD2TygcAKP-vK-o2OxAAJ_787jiZLfDkrZ2A&s",
        "헤드셋": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTpmcDy5he8qTx1CD8iH-2HUNlAFD6rNC09uQ&s",
        "노트북": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS9CoQ0GVDqO4bjBgISGC7IJ8YivkleuFpY0A&s",
        "USB 메모리": "https://kr.element14.com/productimages/large/en_GB/MD00322-40.jpg",
        "태블릿": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRYxj8lsDIZkX6a0Hf4FaWl939JMSAxknplUA&s"
    }

    products = []
    for n in names:
        price = random.randrange(10000, 500000, 1000)
        tag = random.choice(tags)
        image_url = product_images[n]  # 여기서 전자제품 이미지로 한정
        products.append({
            "name": n,
            "price": price,
            "tag": tag,
            "image": image_url
        })
    return products


# 쇼핑몰 카드 UI로 상품 리스트 렌더링
def render_products_as_cards(products, title):
    st.markdown(f"### {title}")
    for i in range(0, len(products), 3):
        cols = st.columns(3)
        for col, p in zip(cols, products[i:i+3]):
            with col:
                card_html = f"""
                <div style="
                    background-color: #ffffff;
                    border-radius: 12px;
                    padding: 10px;
                    margin-bottom: 14px;
                    box-shadow: 0 1px 4px rgba(0,0,0,0.08);
                    border: 1px solid #f0f0f0;
                    ">
                    <img src="{p['image']}" style="width:100%; border-radius: 8px; margin-bottom: 8px;">
                    <div style="font-size: 13px; color: #888;">AI 쇼핑몰 · 추천</div>
                    <div style="font-weight: 700; font-size: 15px; margin: 4px 0 6px 0; color:#000000;">
                        상품명: {p['name']}
                    </div>
                    <div style="font-size: 18px; font-weight: 800; color: #ff4b4b;">
                        {p['price']:,}원
                    </div>
                    <div style="font-size: 12px; color: #666; margin-top: 4px;">
                        {p['tag']} · 리뷰 ★4.8
                    </div>
                </div>
                """
                st.markdown(card_html, unsafe_allow_html=True)


# -------------------------
# Streamlit UI 기본 설정
# -------------------------
st.set_page_config(page_title="쇼핑몰 가격 정렬기", page_icon="🛒", layout="wide")

st.markdown(
    """
    <style>
    .main {
        background-color: #f5f5f7;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="padding: 10px 0 16px 0;">
        <h1 style="margin-bottom:4px;">🛒 쇼핑몰 상품 가격 정렬</h1>
        <div style="color:#666;">퀵정렬(Quick Sort)로 상품 가격을 오름차순 / 내림차순으로 정렬해보는 데모입니다.</div>
    </div>
    """,
    unsafe_allow_html=True
)

# 세션 상태 초기화
if "products" not in st.session_state:
    st.session_state.products = None
if "order" not in st.session_state:
    st.session_state.order = None
if "sorted" not in st.session_state:
    st.session_state.sorted = None

# 상단 컨트롤 영역
top_col1, top_col2, top_col3 = st.columns([1, 1, 2])

with top_col1:
    if st.button("📦 상품 불러오기", use_container_width=True):
        st.session_state.products = init_products()
        st.session_state.sorted = None

with top_col2:
    if st.session_state.products:
        st.session_state.order = st.radio(
            "정렬 방식",
            ["가격 오름차순", "가격 내림차순"],
            horizontal=True,
        )
    else:
        st.write("정렬 방식")

with top_col3:
    if st.session_state.products and st.session_state.order:
        if st.button("🚀 정렬하기", use_container_width=True):
            if st.session_state.order == "가격 오름차순":
                st.session_state.sorted = quick_sort(
                    st.session_state.products,
                    key=lambda x: x["price"]
                )
            else:
                st.session_state.sorted = list(
                    reversed(
                        quick_sort(
                            st.session_state.products,
                            key=lambda x: x["price"]
                        )
                    )
                )

# ⬇ 여기서부터 화면에 보여주기 로직

# 1) 상품 불러왔지만 아직 정렬 안 함 → 불러온 상품 보여주기
if st.session_state.products and not st.session_state.sorted:
    render_products_as_cards(st.session_state.products, "📦 불러온 상품")

# 2) 정렬까지 끝난 상태 → “정렬된 상품만” 쇼핑몰 카드로 보여줌
if st.session_state.sorted:
    render_products_as_cards(st.session_state.sorted, "📊 정렬된 상품 (쇼핑몰 정렬 결과)")


# -------------------------
# 아래는 코드 보기 (이전처럼 유지)
# -------------------------
try:
    with open(__file__, "r", encoding="utf-8") as f:
        full_code = f.read()
except NameError:
    full_code = "이 환경에서는 __file__을 사용할 수 없습니다.\napp.py 파일 내용을 직접 붙여 넣어 주세요."

with st.expander("📜 전체 앱 코드 보기"):
    st.code(full_code, language="python")

with st.expander("✨ 이 중에서 '퀵정렬' 관련 코드만 따로 보기"):
    st.markdown("**1) 퀵정렬 함수 정의 부분**")
    st.code(
        '''def quick_sort(a, key=lambda x: x):
    n = len(a)
    if n <= 1:
        return a

    pivot = a[-1]
    g1 = []
    g2 = []

    for i in range(0, n - 1):
        if key(a[i]) < key(pivot):
            g1.append(a[i])
        else:
            g2.append(a[i])

    return quick_sort(g1, key) + [pivot] + quick_sort(g2, key)''',
        language="python"
    )

    st.markdown("**2) 퀵정렬이 실제로 사용되는 부분(호출 부분)**")
    st.code(
        '''if st.session_state.order == "가격 오름차순":
    st.session_state.sorted = quick_sort(
        st.session_state.products,
        key=lambda x: x["price"]
    )
else:
    st.session_state.sorted = list(
        reversed(
            quick_sort(
                st.session_state.products,
                key=lambda x: x["price"]
            )
        )
    )''',
        language="python"
    )
