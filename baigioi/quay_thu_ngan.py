import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Lane:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_last(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def remove_first(self):
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return value

    def to_text(self):
        parts, current = [], self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])


class Store:
    def __init__(self):
        self.lanes = (Lane(), Lane())
        self.next_number = 101


def make_store():
    store = Store()
    for number, lane in [(101, 0), (102, 1), (103, 1), (104, 0), (105, 0), (106, 1), (107, 1), (108, 1), (109, 0), (110, 1)]:
        store.lanes[lane].add_last(number)
    store.next_number = 111
    store.lanes[1].remove_first()
    return store


def make_big_lanes(n):
    a, b = Lane(), Lane()
    for k in range(n):
        a.add_last(2 * k)
        b.add_last(2 * k + 1)
    return a, b


def lane_index(text):
    text = text.strip()
    if text not in ("1", "2"):
        raise ValueError("Quầy phải là 1 hoặc 2")
    return int(text) - 1


def join(store, lane_text):
    index = lane_index(lane_text)
    number = store.next_number
    store.lanes[index].add_last(number)
    store.next_number += 1
    return number


def serve(store, lane_text):
    index = lane_index(lane_text)
    lane = store.lanes[index]
    if lane.head is None:
        raise ValueError(f"Quầy {index + 1} không có khách")
    return lane.remove_first()


def merge_v1(a, b):
    moved = 0
    while b.head is not None:
        node = b.head
        b.head = node.next
        if b.head is None:
            b.tail = None
        moved += 1
        node.next = None
        if a.head is None:
            a.head = node
            a.tail = node
        elif node.value < a.head.value:
            node.next = a.head
            a.head = node
        else:
            current = a.head
            while current.next is not None and current.next.value <= node.value:
                current = current.next
            node.next = current.next
            current.next = node
            if node.next is None:
                a.tail = node
    return moved


def merge_v2(a, b):
    moved = 0
    current = b.head
    while current is not None:
        moved += 1
        current = current.next
    if a.head is None:
        if b.head is None:
            return 0
        a.head = b.head
        a.tail = b.tail
        b.head = None
        b.tail = None
        return moved
    if b.head is None:
        return 0
    if b.head.value < a.head.value:
        current = b.head
        b.head = b.head.next
    else:
        current = a.head
        a.head = a.head.next
    current.next = None
    result_head = current
    result_tail = current
    while a.head is not None and b.head is not None:
        if b.head.value < a.head.value:
            next_node = b.head
            b.head = b.head.next
        else:
            next_node = a.head
            a.head = a.head.next
        next_node.next = None
        result_tail.next = next_node
        result_tail = next_node
    if a.head is not None:
        result_tail.next = a.head
        result_tail = a.tail
    elif b.head is not None:
        result_tail.next = b.head
        result_tail = b.tail
    a.head = result_head
    a.tail = result_tail
    b.head = None
    b.tail = None
    return moved


def benchmark(sizes, number=1):
    rows = []
    timer = timeit.default_timer
    for n in sizes:
        total_v1 = 0
        total_v2 = 0
        for _ in range(number):
            lane1, lane2 = make_big_lanes(n)
            start = timer()
            merge_v1(lane1, lane2)
            total_v1 += timer() - start
            lane1, lane2 = make_big_lanes(n)
            start = timer()
            merge_v2(lane1, lane2)
            total_v2 += timer() - start
        rows.append((n, total_v1 * 1000 / number, total_v2 * 1000 / number))
    return rows
