def read_input(inpf):
    with open(inpf) as f:
        tiles = []
        for line in f:
            if not line.strip():
                continue
            x, y = [int(n.strip()) for n in line.split(',')]
            tiles.append(Point(x, y))
        return tiles

class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def rect_area(self, p):
        return (abs(self.x - p.x)+1) * (abs(self.y - p.y)+1)
    
    def rect_points(self, p):
        return (
            self,
            p,
            Point(self.x, p.y),
            Point(p.x, self.y),
        )
    
    def __repr__(self):
        return f'({self.x}, {self.y})'
    
    def __str__(self):
        return self.__repr__()
    
    def __eq__(self, o):
        if not isinstance(o, Point):
            return False
        return self.x == o.x and self.y == o.y
    
    def __hash__(self):
        return hash((self.x, self.y))

def within_rect(r1, r2, p):
    x1, x2 = min(r1.x, r2.x), max(r1.x, r2.x)
    y1, y2 = min(r1.y, r2.y), max(r1.y, r2.y)
    return p.x > x1 and p.x < x2 and p.y > y1 and p.y < y2


def part1(tiles):
    max_area = 0
    for i, p1 in enumerate(tiles[0:-1]):
        for p2 in tiles[i+1:]:
            area = p1.rect_area(p2)
            if area >= max_area:
                max_area = area
    return max_area

def intersecting_lines(lines, p1, p2):
    xmin = min([p1.x, p2.x])
    xmax = max([p1.x, p2.x])
    ymin = min([p1.y, p2.y])
    ymax = max([p1.y, p2.y])
    intersecting = []
    for l in lines:
        l1, l2 = l
        if l1.x == l2.x:
            # vertical line
            # line x must be between xmin and xmax
            y1, y2 = (l1.y, l2.y) if l1.y < l2.y else (l2.y, l1.y)
            if l1.x >= xmin and l1.x <= xmax and y1 <= ymax and y2 >= ymin:
                intersecting.append(l)
        else:
            # horizontal line
            x1, x2 = (l1.x, l2.x) if l1.x < l2.x else (l2.x, l1.x)
            if l1.y >= ymin and l1.y <= ymax and x1 <= xmax and x2 >= xmin:
                intersecting.append(l)
    return intersecting

def intersecting_lines_but_not_touching(lines, p1, p2):
    xmin = min([p1.x, p2.x])
    xmax = max([p1.x, p2.x])
    ymin = min([p1.y, p2.y])
    ymax = max([p1.y, p2.y])
    intersecting = []
    for l in lines:
        l1, l2 = l
        if l1.x == l2.x:
            # vertical line
            # line x must be between xmin and xmax
            y1, y2 = (l1.y, l2.y) if l1.y < l2.y else (l2.y, l1.y)
            if l1.x > xmin and l1.x < xmax and y1 < ymax and y2 > ymin:
                intersecting.append(l)
        else:
            # horizontal line
            x1, x2 = (l1.x, l2.x) if l1.x < l2.x else (l2.x, l1.x)
            if l1.y > ymin and l1.y < ymax and x1 < xmax and x2 > xmin:
                intersecting.append(l)
    return intersecting

def rect_points(p1, p2):
    xmin = min([p1.x, p2.x])
    xmax = max([p1.x, p2.x])
    ymin = min([p1.y, p2.y])
    ymax = max([p1.y, p2.y])
    return [
        Point(xmin, ymin),
        Point(xmin, ymax),
        Point(xmax, ymin),
        Point(xmax, ymax),
    ]

def point_inside(vlines, p):
    lines = intersecting_lines(vlines, p, Point(0, p.y))
    if not len(lines):
        return False
    if len(lines) % 2 == 1:
        return True
    if lines[-1].y == p.y:
        return True # on the boundary
    return False

def all_points_inside(vlines, rps):
    for p in rps:
        if not point_inside(vlines, p):
            return False
    return True

def part2(tiles):
    poly = []
    p = tiles[0]
    for n in tiles[1:]:
        poly.append((p, n))
        p = n
    poly.append((p, tiles[0]))
    vlines = []
    for l in poly:
        if l[0].y == l[1].y:
            vlines.append(l)
    vlines = list(sorted(vlines, key=lambda l: l[0].y))

    max_area = 0
    max_rect = None
    for i, p1 in enumerate(tiles[:-1]):
        for p2 in tiles[i+1:]:
            lines = intersecting_lines_but_not_touching(poly, p1, p2)
            good = True
            rps = set(rect_points(p1, p2))
            for l in lines:
                if l[0] not in rps and l[1] not in rps:
                    good = False
                    break
            if good and all_points_inside(vlines, rps):
                area = p1.rect_area(p2)
                if area > max_area:
                    max_area = area
                    max_rect = (p1, p2)
    print('Max rect: ', max_rect)
    return max_area


print('Part 1:', part1(read_input('input')))
print('Part 2:', part2(read_input('input')))