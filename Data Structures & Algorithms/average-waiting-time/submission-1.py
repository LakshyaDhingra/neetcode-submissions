class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        time = 0
        total = 0
        length = len(customers)

        for arrival, order in customers:
            if time > arrival:
                total += time - arrival
            else:
                time = arrival
            total += order
            time += order
        return total/length