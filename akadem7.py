state = (0, 0)


def is_goal(state):
    x, y = state
    return x == 2 or y == 2


def fill_first(state):
    x, y = state
    if x == 4:
        return state
    return (4, y)


def fill_second(state):
    x, y = state
    if y == 7:
        return state
    return (x, 7)


def empty_first(state):
    x, y = state
    if x == 0:
        return state
    return (0, y)


def empty_second(state):
    x, y = state
    if y == 0:
        return state
    return (x, 0)


def pour_first_to_second(state):
    x, y = state

    if x == 0 or y == 7:
        return state

    free_space = 7 - y
    amount = min(x, free_space)

    return (x - amount, y + amount)


def pour_second_to_first(state):
    x, y = state

    if y == 0 or x == 4:
        return state

    free_space = 4 - x
    amount = min(y, free_space)

    return (x + amount, y - amount)


# список всех возможных действий
actions = [
    fill_first,
    fill_second,
    empty_first,
    empty_second,
    pour_first_to_second,
    pour_second_to_first
]


# план из задания 4
plan = [
    fill_second,
    pour_second_to_first,
    empty_first,
    pour_second_to_first,
    fill_second,
    pour_second_to_first,
    empty_first,
    pour_second_to_first
]


state = (0, 0)

print("Начальное состояние:", state)

for action in plan:
    old_state = state
    new_state = action(state)

    if new_state == old_state:
        print(action.__name__, "не выполнено, состояние не изменилось:", state)
    else:
        state = new_state
        print(action.__name__, "->", state)

print("Цель достигнута:", is_goal(state))