"""Print the bridge cue sheet. Frame offsets use a zero-based 24 fps timeline."""
import csv
import sys

def cable_time(bank, j):
    return .625 + (j * 2 + bank) * .15625

def cues():
    for j in range(13):
        for bank in range(2):
            offset = cable_time(bank, j)
            yield bank, j, 630 + round(24 * offset), 630 / 24 + offset

if __name__ == "__main__":
    out = csv.writer(sys.stdout)
    out.writerow(["bank", "pair_in_bank", "frame", "seconds"])
    out.writerows(cues())
