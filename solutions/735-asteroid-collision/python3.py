class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        if asteroids:
            stack = [asteroids[0]]
        else:
            return []

        for i in range (1, len(asteroids)):
            asteroid = asteroids[i]
            curr_destroyed = False
            while stack:
                # check for collision
                if asteroid < 0 and stack[-1] > 0:
                    # if current is smaller destory current
                    if abs(asteroid) < abs(stack[-1]):
                        curr_destroyed = True
                        break
                    # if old is smaller destroy old
                    elif abs(asteroid) > abs(stack[-1]):
                        stack.pop()
                    # if both same size destroy both
                    else:
                        stack.pop()
                        curr_destroyed = True
                        break
                else:
                    break
            if not curr_destroyed:
                stack.append(asteroid)
        
        return stack
