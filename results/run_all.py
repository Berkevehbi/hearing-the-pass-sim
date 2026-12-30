"""Rebuild walks.csv, summary.md and the figures: python results/run_all.py"""
import analyse
import figures
import make_walks


def main():
    print("wrote %d walks to walks.csv" % len(make_walks.write()))
    analyse.main()
    figures.main()


if __name__ == "__main__":
    main()
