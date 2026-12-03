class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        events = {}

        for ppl, start, end in trips:
            events[start] = events.get(start, 0) + ppl
            events[end] = events.get(end, 0) - ppl
        
        sorted_events = sorted(list(events.items()))
        curr_passengers = 0

        for _, passengers in sorted_events:
            curr_passengers += passengers
            if curr_passengers > capacity:
                return False

        return True