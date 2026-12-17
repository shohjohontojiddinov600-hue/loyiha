class Task:
    """Vazifa obyektini ifodalovchi klass."""

    def __init__(self, priority: int, title: str):
        self.priority = priority  # 1 = Eng yuqori muhimlik, 2 = O'rta, 3 = Past...
        self.title = title

    def __lt__(self, other):
        # Min-Heap taqqoslash qoidasi: kichik raqam yuqori turadi
        return self.priority < other.priority

    def __repr__(self):
        return f"[Muhimlik: {self.priority}] {self.title}"


class MinHeap:
    """Noldan yozilgan Min-Heap ma'lumotlar tuzilmasi."""

    def __init__(self):
        self.heap = []

    def is_empty(self) -> bool:
        return len(self.heap) == 0

    def size(self) -> int:
        return len(self.heap)

    def peek(self):
        """Eng muhim (ildizdagi) elementni o'chirmasdan ko'rish."""
        if self.is_empty():
            return None
        return self.heap[0]

    def push(self, item):
        """Yangi element qo'shish va yuqoriga ko'tarish (Heapify Up)."""
        self.heap.append(item)
        self._sift_up(len(self.heap) - 1)

    def pop(self):
        """Eng kichik (eng muhim) elementni ajratib olish (Heapify Down)."""
        if self.is_empty():
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]
        # Oxirgi elementni ildizga olib kelib, pastga tushiramiz
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return root

    def _sift_up(self, index: int):
        parent = (index - 1) // 2
        while index > 0 and self.heap[index] < self.heap[parent]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = (index - 1) // 2

    def _sift_down(self, index: int):
        n = len(self.heap)
        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest != index:
                self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
                index = smallest
            else:
                break


class PriorityToDoList:
    """Min-Heap asosida ishlovchi Ustuvor To-Do ro'yxati."""

    def __init__(self):
        self.pq = MinHeap()

    def add_task(self, priority: int, title: str):
        task = Task(priority, title)
        self.pq.push(task)
        print(f"Qo'shildi -> {task}")

    def next_task(self):
        task = self.pq.peek()
        if task:
            print(f"Navbatdagi eng muhim vazifa -> {task}")
        else:
            print("Ro'yxat bo'sh!")

    def complete_task(self):
        task = self.pq.pop()
        if task:
            print(f"Bajarildi va o'chirildi -> {task}")
        else:
            print("Bajarish uchun vazifa yo'q!")

    def show_all_sorted(self):
        """Heap buzilmasligi uchun nusxa olib barcha vazifalarni tartib bilan chiqaradi."""
        if self.pq.is_empty():
            print("Vazifalar ro'yxati bo'sh.")
            return

        print("\n--- Barcha vazifalar (muhimlik bo'yicha) ---")
        temp_heap = MinHeap()
        temp_heap.heap = self.pq.heap.copy()
        step = 1
        while not temp_heap.is_empty():
            print(f"{step}. {temp_heap.pop()}")
            step += 1
        print("-------------------------------------------\n")


# --- Dasturni sinab ko'rish (CLI interfeys) ---
def main():
    todo = PriorityToDoList()

    # Boshlang'ich test ma'lumotlari
    todo.add_task(3, "Kitob o'qish")
    todo.add_task(1, "Server xatosini tuzatish")
    todo.add_task(2, "Dars jadvalini tayyorlash")
    todo.add_task(1, "Mijozga shoshilinch qo'ng'iroq qilish")

    while True:
        print("\n1. Vazifa qo'shish")
        print("2. Navbatdagi eng muhim vazifani ko'rish")
        print("3. Eng muhim vazifani bajarish")
        print("4. Barcha vazifalarni muhimlik tartibida ko'rish")
        print("5. Chiqish")

        tanlov = input("Tanlovingizni kiriting (1-5): ").strip()

        if tanlov == "1":
            try:
                title = input("Vazifa nomi: ").strip()
                priority = int(
                    input("Muhimlik darajasi (1 - eng yuqori, 2 - o'rta, 3 - past): ")
                )
                todo.add_task(priority, title)
            except ValueError:
                print("Xato: Muhimlik darajasi butun son bo'lishi kerak!")
        elif tanlov == "2":
            todo.next_task()
        elif tanlov == "3":
            todo.complete_task()
        elif tanlov == "4":
            todo.show_all_sorted()
        elif tanlov == "5":
            print("Dastur yakunlandi.")
            break
        else:
            print("Noto'g'ri buyruq tanlandi.")


if __name__ == "__main__":
    main()

