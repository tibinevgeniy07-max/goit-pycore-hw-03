import random
def get_ticket_numbers(min_num = 1 , max_num = 1000, quantity = 5):
    ticket = []
    numbers = 0
    if 1 <= min_num < max_num <= 1000 and  0 < quantity <= max_num - min_num + 1:
        while numbers < quantity:
            choice = random.randint(min_num, max_num)
            if choice not in ticket:
                ticket.append(choice)
                numbers += 1

    ticket.sort()
    return ticket

lottery_numbers = get_ticket_numbers(1, 100, 10)
print("Ваші лотерейні числа:", lottery_numbers)