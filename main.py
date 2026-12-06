import os

LINE = "By mid-2027 gas hits $11 a gallon at the pump and grandpa grins, 'I walked uphill both ways, now you will too.'"

def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
