import random
def get_ticket_numbers(min_num =1 , max_num = 1000, quantity = 5):
    ticket = set()
    numbers = 0
    if min_num >= 1 and max_num <= 1000 and min_num < max_num and quantity > 0 and quantity <= max_num - min_num + 1:
        while numbers < quantity:
            choice = random.randint(min_num, max_num)
            ticket.add(choice)
            numbers += 1

    print (ticket)
    return ticket

lottery_numbers = get_ticket_numbers(1, 100, 10)
print("Ваші лотерейні числа:", lottery_numbers)