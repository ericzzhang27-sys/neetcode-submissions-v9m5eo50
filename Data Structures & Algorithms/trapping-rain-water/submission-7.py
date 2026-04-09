class Solution:
    def trap(self, height):
        n = len(height)
        if n < 3:
            return 0

        left = 0
        right = 1
        area = 0

        # find m safely
        m = n - 1
        for i in range(n - 1, 0, -1):
            if height[i] > height[i - 1]:
                m = i
                break

        # phase 1
        while right <= m:
            if height[right] > 0 and height[left] == 0:
                left = right
                right += 1
            elif height[right] == 0 or height[right] < height[left]:
                right += 1
            else:  # height[right] > 0 and height[right] >= height[left]
                waterline = height[left] if height[left] < height[right] else height[right]
                ground = 0
                for i in range(left + 1, right):
                    ground += height[i] if height[i] < waterline else waterline
                area += waterline * (right - left - 1) - ground
                left = right
                right += 1

        # phase 2
        right = m
        while left < right:
            if height[left] >= height[right]:
                waterline = height[right] if height[right] < height[left] else height[left]
                ground = 0
                for i in range(left + 1, right):
                    ground += height[i] if height[i] < waterline else waterline
                area += waterline * (right - left - 1) - ground
                right = left  # avoid overlap/double count
            left += 1

        return area
