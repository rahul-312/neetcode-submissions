class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # cars = []

        # for i in range(len(position)):
        #     time = (target - position[i]) / speed[i]
        #     cars.append((position[i], time))

        # fleets = 0

        # while cars:
        #     # Find the car closest to the destination
        #     front = max(cars, key=lambda car: car[0])

        #     fleet_time = front[1]
        #     fleets += 1

        #     remaining = []
        #     blocked = False

        #     # Process cars from front to back
        #     cars.sort(reverse=True)

        #     for pos, time in cars[1:]:
        #         if time > fleet_time:
        #             blocked = True

        #         if blocked:
        #             remaining.append((pos, time))

        #     cars = remaining

        # return fleets

        cars = list(zip(position, speed))
        cars.sort(reverse=True)

        stack = []

        for pos, spd in cars:
            time = (target - pos) / spd

            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack)