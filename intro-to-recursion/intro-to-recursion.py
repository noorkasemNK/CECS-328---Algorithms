import math
import re


# Takes the string of points and sorts them by x value, then y value
def sort_str(point_str):
    # Returns str as a set of tuples
    numbers = list(map(float, re.findall(r'-?\d+\.?\d*', point_str)))
    points = [(numbers[i], numbers[i + 1]) for i in range(0, len(numbers), 2)]
    points.sort(key=lambda p: (p[0], p[1]))

    return points


def brute_force(points):
    if len(points) == 1:
        return float("inf")
    elif len(points) == 2:
        ed = math.sqrt((points[1][0] - points[0][0]) ** 2 + (points[1][1] - points[0][1]) ** 2)
        return ed
    else:
        # I choose to put the 3 values into a list and return the lowest one.
        ed = []

        # points 1 and 2
        temp_ed = math.sqrt((points[1][0] - points[0][0]) ** 2 + (points[1][1] - points[0][1]) ** 2)
        ed.append(temp_ed)

        # points 1 and 3
        temp_ed = math.sqrt((points[2][0] - points[0][0]) ** 2 + (points[2][1] - points[0][1]) ** 2)
        ed.append(temp_ed)

        # points 2 and 3
        temp_ed = math.sqrt((points[2][0] - points[1][0]) ** 2 + (points[2][1] - points[1][1]) ** 2)
        ed.append(temp_ed)

        return min(ed)


def strip_closest(strip, d):
    # strip is sorted by y
    best = d
    n = len(strip)

    for i in range(n):
        j = i + 1
        # only compare while y difference is smaller than best
        while j < n and (strip[j][1] - strip[i][1]) < best:
            best = min(best, math.dist(strip[i], strip[j]))
            j += 1

    return best


def cpp(points):
    # Brute forces once the problem is small enough (<=3)
    if len(points) <= 3:
        ed = brute_force(points)
        return ed

    else:
        # split points into 2 halves
        mid = len(points) // 2
        left_half = points[:mid]
        right_half = points[mid:]

        ed_right = cpp(right_half)
        ed_left = cpp(left_half)

        if ed_right < ed_left:
            ed = ed_right
        else:
            ed = ed_left

    # Separator x-value (vertical line)
    mid_x = points[mid][0]

    # Box stuff
    strip = [p for p in points if abs(p[0] - mid_x) < ed]

    # Sort strip by y and check close neighbors
    strip.sort(key=lambda p: p[1])
    return min(ed, strip_closest(strip, ed))


# insert points as string
def main():
    for i in range(10):
        filename = str(i + 1) + ".txt"

        # Open the file in read mode
        file = open(filename, "r")

        # Read the entire content of the file
        content = file.read()
        # print(content)

        # Close the file
        file.close()

        points = sort_str(content)

        cp = round(cpp(points), 3)
        print("The answer to question #" + str(i + 1) + " is " + str(cp))

    return


main()