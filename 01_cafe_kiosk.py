# [초보 코딩연습 #01] 파이썬 카페 키오스크 만들기 — 문제 (TODO 1~8)
# 블로그: https://bareulbit.tistory.com/10
# cafe_kiosk.py — 아래 TODO를 채워 완성하세요.

# 메뉴 데이터: 이름 -> 가격
menu = {
    "아메리카노": 4500,
    "카페라떼": 5000,
    "카푸치노": 5000,
    "바닐라라떼": 5500,
    "녹차라떼": 5500,
    "아이스티": 4000,
}

# 재고 데이터: 이름 -> 재고 수량
stock = {
    "아메리카노": 10,
    "카페라떼": 8,
    "카푸치노": 5,
    "바닐라라떼": 0,
    "녹차라떼": 7,
    "아이스티": 12,
}

# 오늘의 판매 기록 (영수증 목록)
sales = []


def show_menu():
    """TODO 1: 메뉴판 출력"""
    # "=== 메뉴판 ===" 출력 후 각 메뉴를 "아메리카노: 4,500원" 형식으로 출력
    # 재고가 0인 메뉴는 "바닐라라떼: 5,500원 (품절)" 처럼 표시
    pass


def order_total(order):
    """TODO 2: 주문 금액 계산"""
    # order는 {메뉴이름: 수량} 딕셔너리. 총금액을 반환하세요.
    # 예: {"아메리카노": 2, "카페라떼": 1} -> 14000
    pass


def apply_discount(total, is_member):
    """TODO 3: 할인 적용"""
    # 회원(is_member=True)이면 10% 할인, 아니면 할인 없음
    # 총액이 20,000원 이상이면 추가로 5% 할인 (회원 할인과 중복 가능)
    # 최종 금액을 정수로 반환 (예: 20000, 회원 -> 20000*0.9*0.95 = 17100)
    pass


def check_stock(order):
    """TODO 4: 재고 확인"""
    # 주문 수량이 재고보다 많은 메뉴가 있으면 그 메뉴 이름 목록을 반환
    # 모두 충분하면 빈 리스트 반환
    pass


def process_order(order, is_member=False):
    """TODO 5: 주문 처리"""
    # 재고 부족 메뉴가 있으면 "재고 부족: 메뉴1, 메뉴2" 출력 후 None 반환
    # 충분하면 재고 차감, 총액/할인 후 금액 계산
    # 영수증 딕셔너리 {"order": order, "total": 총액, "final": 최종금액}를
    # sales에 추가하고 반환
    pass


def best_seller():
    """TODO 6: 오늘 가장 많이 팔린 메뉴"""
    # sales를 집계해 (메뉴이름, 총수량) 반환, 판매 기록이 없으면 None
    pass


def daily_revenue():
    """TODO 7: 오늘 총 매출"""
    # sales의 final 합계를 반환
    pass


def restock(name, qty):
    """TODO 8: 재고 보충"""
    # 메뉴에 있는 이름이면 재고를 qty만큼 늘리고 새 재고 반환
    # 없는 메뉴면 "없는 메뉴입니다" 출력 후 None 반환
    pass


if __name__ == "__main__":
    show_menu()
    print(process_order({"아메리카노": 2, "카페라떼": 1}, is_member=True))
    print(process_order({"바닐라라떼": 1}))
    print(process_order({"녹차라떼": 4, "아이스티": 2}))
    print("베스트셀러:", best_seller())
    print("오늘 매출:", daily_revenue(), "원")
    print(restock("바닐라라떼", 5))
    show_menu()
