import os

# Half-width bipartite bitboard BFS, two layers per round.
# Odd stride W makes flattened index parity equal cell colour, so the
# even/odd slices of the translated grid are the two colour boards,
# each a Python int with one bit per cell of that colour.  A round
# expands the frontier through the opposite colour (masked by its
# free board) and back (masked by the still-unvisited source board),
# so no visited set is kept for the middle layer.  Search starts at
# the lower-index endpoint (min-limb), the goal test is gated by the
# Manhattan distance, and every 32 rounds the boards are rebased
# down past the lowest frontier/unvisited bit to shrink limb span.
# Odd column counts get their pad column by turning each row's LF
# into two wall bytes with one C-level replace.

tab = bytes(48 if i in (35, 10) else 49 for i in range(256))
idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = [n for n in os.listdir(idir) if n.endswith(".in")][0]
fd = os.open(idir + "/" + name, os.O_RDONLY)
data = os.read(fd, os.fstat(fd).st_size)
os.close(fd)

answers = []
pos = data.index(b"\n")
total = int(data[:pos])
pos += 1
for _ in range(total):
    nl = data.index(b"\n", pos)
    sp = data.index(b" ", pos)
    rows = int(data[pos:sp])
    cols = int(data[sp + 1:nl])
    pos = nl + 1
    seg = data[pos:pos + rows * (cols + 1)]
    pos += rows * (cols + 1)
    if cols & 1:
        width = cols + 2
        padded = seg.replace(b"\n", b"##")
    else:
        width = cols + 1
        padded = seg
    text = padded.translate(tab)
    if len(text) & 1:
        free0 = int(text[::-2], 2)
        free1 = int(text[-2::-2] or b"0", 2)
    else:
        free0 = int(text[-2::-2], 2)
        free1 = int(text[::-2], 2)
    sr, sc = divmod(seg.find(83), cols + 1)
    er, ec = divmod(seg.find(69), cols + 1)
    src = sr * width + sc
    dst = er * width + ec
    if dst < src:
        src, dst = dst, src
    manh = abs(sr - er) + abs(sc - ec)
    half = (width - 1) // 2
    spar = src & 1
    avail = (free0 if spar == 0 else free1) ^ (1 << (src >> 1))
    free_opp = free1 if spar == 0 else free0
    goal = 1 << (dst >> 1)
    gpar = dst & 1
    front = 1 << (src >> 1)
    dist = 0
    rounds = 0
    answer = -1
    while front:
        if spar == 0:
            mid = (front | (front >> 1) | (front << half)
                   | (front >> (half + 1))) & free_opp
            if gpar == 1 and dist + 1 >= manh and mid & goal:
                answer = dist + 1
                break
            front = ((mid << 1) | mid | (mid << (half + 1))
                     | (mid >> half)) & avail
        else:
            mid = ((front << 1) | front | (front << (half + 1))
                   | (front >> half)) & free_opp
            if gpar == 0 and dist + 1 >= manh and mid & goal:
                answer = dist + 1
                break
            front = (mid | (mid >> 1) | (mid << half)
                     | (mid >> (half + 1))) & avail
        avail ^= front
        dist += 2
        if gpar == spar and dist >= manh and front & goal:
            answer = dist
            break
        rounds += 1
        if rounds == 32 and front:
            rounds = 0
            low = min((front & -front).bit_length(),
                      (avail & -avail).bit_length() if avail else 1 << 30)
            low -= 2 * half + 3
            if low > 0:
                front >>= low
                avail >>= low
                free_opp >>= low
                goal >>= low
    answers.append(str(answer))

os.makedirs(odir, exist_ok=True)
out = os.open(odir + "/" + name[:-3] + ".out",
              os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.write(out, ("\n".join(answers) + "\n").encode())
os.close(out)
os._exit(0)
