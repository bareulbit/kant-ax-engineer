# [초보 코딩연습 #02] 파이썬 쇼핑몰 주문 처리기 — 문제 (TODO 1~7)
# 블로그: https://bareulbit.tistory.com/11

# [초보 코딩연습 #02] 쇼핑몰 주문 처리기
# TODO 1~7을 직접 채워보세요!

# 상품 목록: (상품명, 가격, 재고)
products = [
    ("노트북", 1200000, 5),
    ("마우스", 30000, 20),
    ("키보드", 80000, 15),
    ("모니터", 250000, 8),
    ("헤드셋", 60000, 0),
]

# 주문 목록: (고객명, 상품명, 수량)
orders = [
    ("김민수", "노트북", 1),
    ("이영희", "마우스", 2),
    ("김민수", "키보드", 1),
    ("박철수", "모니터", 2),
    ("이영희", "헤드셋", 1),
    ("최지우", "마우스", 3),
    ("박철수", "키보드", 2),
]

# TODO 1. 상품명 -> 가격 딕셔너리 만들기
# price = {}
# for name, p, stock in products:
#     price[name] = ???

# TODO 2. 주문별 금액 계산하기 (가격 x 수량)
# for customer, item, qty in orders:
#     amount = ???
#     print(customer, item, qty, amount)

# TODO 3. 고객별 총 주문 금액 구하기
# customer_total = {}
# for customer, item, qty in orders:
#     amount = price[item] * qty
#     if customer in customer_total:
#         customer_total[customer] += ???
#     else:
#         customer_total[customer] = ???
# print(customer_total)

# TODO 4. 10만원 이상 주문한 고객에게 5% 할인 적용하기
# for customer, total in customer_total.items():
#     if total >= 100000:
#         final = ???
#     else:
#         final = total
#     print(customer, total, "->", final)

# TODO 5. 상품별 판매 수량 집계하기
# item_count = {}
# (TODO 3과 같은 방식으로 채워보세요)

# TODO 6. 가장 많이 팔린 상품 찾기
# best = max(item_count, key=item_count.get)
# print("베스트셀러:", best, item_count[best], "개")

# TODO 7. 재고 부족 상품 확인하기 (재고 0이거나 판매수량 > 재고)
# stock_dict = {name: stock for name, p, stock in products}
# for item, count in item_count.items():
#     if ??? :
#         print("재고 부족:", item)
