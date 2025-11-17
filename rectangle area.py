class Solution:
    def computeArea(self, ax1, ay1, ax2, ay2, bx1, by1, bx2, by2):
        # Area of rectangle A
        areaA = (ax2 - ax1) * (ay2 - ay1)

        # Area of rectangle B
        areaB = (bx2 - bx1) * (by2 - by1)

        # Compute overlap width
        overlapWidth = min(ax2, bx2) - max(ax1, bx1)

        # Compute overlap height
        overlapHeight = min(ay2, by2) - max(ay1, by1)

        # If they overlap, overlap area must be positive
        overlapArea = 0
        if overlapWidth > 0 and overlapHeight > 0:
            overlapArea = overlapWidth * overlapHeight

        # Total area = areaA + areaB - overlap
        return areaA + areaB - overlapArea
