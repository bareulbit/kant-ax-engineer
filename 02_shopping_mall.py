# [초보 코딩연습 #02] 파이썬 쇼핑몰 주문 처리기 — 문제 (TODO 1~7)
# 블로그: https://bareulbit.tistory.com/11
# order_processor.py — 아래 TODO를 채워 완성하세요.
# 상품을 담고, 쿠폰을 적용하고, 배송비까지 계산해 최종 결제 금액을 구하는 프로그램입니다.

# 상품 데이터: 이름 -> {가격, 재고}
products = {
    "키보드": {"price": 30000, "stock": 5},
    "마우스": {"price": 15000, "stock": 10},
    "모니터": {"price": 200000, "stock": 3},
    "노트북": {"price": 1200000, "stock": 2},
    "헤드셋": {"price": 80000, "stock": 0},
}

# 쿠폰 데이터: 코드 -> 할인율
coupons = {
    "WELCOME10": 0.10,
    "SALE20": 0.20,
    "VIP30": 0.30,
}

# 장바구니: 상품이름 -> 수량
cart = {}


def add_to_cart(name, qty):
    """TODO 1: 장바구니에 상품 담기"""
    # 없는 상품이면 "없는 상품입니다" 출력 후 return False
    # 재고가 0이면 "품절된 상품입니다" 출력 후 return False
    # 담은 총수량이 재고를 넘으면 "재고가 부족합니다 (남은 재고: N개)" 출력 후 return False
    # 성공하면 cart에 수량 누적, "{name} {qty}개를 담았습니다" 출력, return True
    pass


def cart_total():
    """TODO 2: 장바구니 상품 금액 합계 반환"""
    # cart를 순회하며 가격*수량 합계 반환 (장바구니가 비어 있으면 0)
    pass


def show_cart():
    """TODO 3: 장바구니 내용 출력"""
    # 비어 있으면 "장바구니가 비어 있습니다" 출력
    # 각 항목: "- 키보드 x2 = 60,000원" 형식, 마지막에 "상품 합계: 60,000원"
    pass


def apply_coupon(code, total):
    """TODO 4: 쿠폰 할인 금액 반환"""
    # 없는 코드면 "유효하지 않은 쿠폰입니다" 출력 후 0 반환
    # 있으면 "쿠폰 적용: {code} ({할인율*100:.0f}% 할인)" 출력 후 int(total * 할인율) 반환
    pass


def shipping_fee(amount):
    """TODO 5: 배송비 계산"""
    # amount(할인 후 금액)가 50,000원 이상이면 0, 아니면 3,000 반환
    # 단, amount가 0이면 0 반환
    pass


def checkout(coupon_code=None):
    """TODO 6: 주문 확정 처리"""
    # 장바구니가 비어 있으면 "장바구니가 비어 있어 주문할 수 없습니다" 출력 후 return None
    # 상품 합계, 쿠폰 할인, 배송비, 최종 결제 금액 계산
    # "=== 주문 완료 ===" 와 함께 각 금액을 "상품 합계: 60,000원" 형식으로 출력
    # 재고 차감, 장바구니 비우기, 최종 금액 반환
    pass


def most_expensive_in_cart():
    """TODO 7: 장바구니에서 가장 비싼 상품 찾기 (단가 기준)"""
    # 비어 있으면 None 반환, 아니면 (이름, 가격) 튜플 반환
    pass


if __name__ == "__main__":
    add_to_cart("키보드", 2)
    add_to_cart("마우스", 1)
    add_to_cart("헤드셋", 1)
    add_to_cart("키보드", 10)
    show_cart()
    print(most_expensive_in_cart())
    checkout("WELCOME10")
    show_cart()
