# [초보 코딩연습 #01] 파이썬 카페 키오스크 만들기 — 문제 (TODO 1~8)
# 블로그: https://bareulbit.tistory.com/10
# TODO를 직접 채워 완성해 보세요.

menu = {
    "아메리카노": 4500,
    "카페라떼": 5000,
    "카푸치노": 5000,
    "바닐라라떼": 5500,
    "녹차라떼": 5500,
}
stock = {name: 10 for name in menu}
cart = []
sales = []

# TODO 1. 메뉴판 출력하기
# 번호, 메뉴 이름, 가격을 한 줄씩 출력하세요.
def show_menu():
    pass

# TODO 2. 주문 담기
# 메뉴 번호와 수량을 입력받아 cart에 (메뉴, 수량, 단가)로 담으세요.
def add_order():
    pass

# TODO 3. 옵션 추가하기
# 샷 추가(+500원), 사이즈 업(+1000원) 옵션을 선택할 수 있게 하세요.
def add_option(item):
    pass

# TODO 4. 영수증 출력하기
# 담은 메뉴, 수량, 금액과 합계를 출력하세요.
def print_receipt():
    pass

# TODO 5. 할인 적용하기
# 일정 금액 이상이면 할인율을 적용하세요.
def apply_discount(total):
    pass

# TODO 6. 결제하기
# 결제 금액을 입력받아 거스름돈을 계산하세요.
def pay(total):
    pass

# TODO 7. 재고 관리하기
# 주문이 확정되면 재고를 차감하고, 재고가 없으면 주문을 막으세요.
def update_stock():
    pass

# TODO 8. 매출 통계 출력하기
# 총 매출, 메뉴별 판매 수량을 출력하세요.
def show_sales():
    pass

if __name__ == "__main__":
    show_menu()
