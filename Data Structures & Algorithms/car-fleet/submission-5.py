class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if not position:
            return 0
            
        cars = [(pos, (target - pos) / speed[i]) for i, pos in enumerate(position)]
        cars.sort(reverse=True)
        
        fleets = 0
        current_time = 0
        
        for _, time in cars:
            if time > current_time:
                fleets += 1
                current_time = time
        
        return fleets