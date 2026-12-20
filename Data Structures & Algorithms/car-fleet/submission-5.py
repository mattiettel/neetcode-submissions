class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        # --- 1. Aggregate car-arrival-pairs and sort descendingly ---
        # Compute arrival time of each car to gauge intersection
        cars = sorted([[float(pos), float((target-pos)/vel)] for pos, vel in zip(position, speed)], key=lambda car: car[0], reverse=True)

        # --- 2. Main Loop: Compare cars by arrival time ---
        n_fleet = len(cars)
        i = 0
        while i < n_fleet-1:
            # A. Remove cars that catch up
            if cars[i+1][1] <= cars[i][1]:
                cars.pop(i+1)
                # Update fleet
                n_fleet = len(cars)
            # B. No more overtakes - next car
            else:
                i+=1

        return n_fleet


            