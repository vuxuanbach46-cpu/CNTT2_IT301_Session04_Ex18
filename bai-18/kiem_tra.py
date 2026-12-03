"""Lập kế hoạch tiết kiệm góp tăng dần cho tính năng "Heo đất" của ví MoMo."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    if amount < 0:
        return "-" + money(-amount)
    if amount < 1000:
        return str(amount)
    return money(amount // 1000) + "." + str(amount % 1000).zfill(3)


LIMIT_MONTHS = 600


def savings_schedule(balance, goal, monthly, step):
    """Lập lịch số dư từng tháng."""

    if goal <= 0 or balance < 0:
        return None
    if balance >= goal:
        return []

    schedule = []

    for month in range(1, LIMIT_MONTHS + 1):

        # Tính mức góp của tháng hiện tại
        contribution = monthly + (month - 1) * step

        # Chỉ cộng tiền nếu mức góp dương
        if contribution > 0:
            balance += contribution

        # Lưu tháng và số dư cuối tháng
        schedule.append((month, balance))

        # Nếu đạt mục tiêu thì trả về lịch
        if balance >= goal:
            return schedule

    return None


def months_needed(balance, goal, monthly, step):
    """Tính số tháng cần góp."""

    schedule = savings_schedule(balance, goal, monthly, step)

    if schedule is None:
        return None

    return len(schedule)


def plan_message(balance, goal, monthly, step):
    """Tạo thông báo trên màn hình Heo đất."""

    if goal <= 0 or balance < 0:
        return "Dữ liệu không hợp lệ."

    schedule = savings_schedule(balance, goal, monthly, step)

    if schedule == []:
        return "Đã đủ mục tiêu."

    if schedule is None:
        return "Không đạt mục tiêu trong 600 tháng, hãy tăng mức góp."

    months = len(schedule)

    # Lấy mức góp của tháng cuối
    last_contribution = monthly + (months - 1) * step

    # Lấy số dư cuối cùng trong lịch
    final_balance = schedule[-1][1]

    return (
        f"Cần {months} tháng, "
        f"tháng cuối góp {money(last_contribution)}đ, "
        f"số dư {money(final_balance)}đ."
    )


if __name__ == "__main__":
    print(plan_message(1000000, 5000000, 800000, 0))
    print(plan_message(0, 10000000, 500000, 100000))
    print(savings_schedule(0, 2000000, 500000, 100000))
    print(plan_message(6000000, 5000000, 800000, 0))
    print(plan_message(0, 3000000, -200000, 100000))
    print(plan_message(0, 5000000, 0, 0))
    print(plan_message(0, 500000000, 100000, 0))
    print(plan_message(0, 0, 100000, 0))
