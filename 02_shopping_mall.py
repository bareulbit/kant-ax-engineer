# [초보 코딩연습 #02] 파이썬 쇼핑몰 주문 처리기 — 문제 (TODO 1~7)
# 블로그: https://bareulbit.tistory.com/11

products = [
    {"id": 1, "name": "키보드", "price": 30000, "stock": 5},
    {"id": 2, "name": "마우스", "price": 15000, "stock": 10},
    {"id": 3, "name": "모니터", "price": 200000, "stock": 3},
    {"id": 4, "name": "노트북", "price": 1200000, "stock": 2},
    {"id": 5, "name": "헤드셋", "price": 80000, "stock": 0},
]

orders = [
    {"user": "김민수", "product_id": 1, "qty": 2},
    {"user": "이영희", "product_id": 2, "qty": 1},
    {"user": "김민수", "product_id": 3, "qty": 1},
    {"user": "박철수", "product_id": 4, "qty": 1},
    {"user": "이영희", "product_id": 5, "qty": 1},
    {"user": "최지우", "product_id": 2, "qty": 3},
]

# TODO 1. 각 주문의 금액을 계산해 출력하세요
# (상품 id로 상품을 찾아 가격 × 수량)

# TODO 2. 10만 원 이상 주문은 10% 할인을 적용해
# 최종 금액을 출력하세요

# TODO 3. 상품별 총 판매 수량을 구하세요

# TODO 4. 사용자별 총 구매 금액을 구하세요
# (할인 적용 후 금액 기준)

# TODO 5. 가장 많이 팔린 상품을 찾으세요
# (판매 수량 기준)

# TODO 6. 재고가 부족한 주문을 찾아내세요
# (주문 수량 > 재고인 경우)

# TODO 7. 처리 가능한 주문만 재고를 차감하고
# 최종 재고 현황을 출력하세요
