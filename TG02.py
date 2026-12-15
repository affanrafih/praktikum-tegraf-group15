""" Largest Monotonically Increasing Subsequence (LIS) """

import os
import random
import time
from bisect import bisect_left, bisect_right

MAX_N_TREE = 18          # tree bisa tumbuh eksponensial
MAX_N_DP = 5000
MAX_PRINT_NODES = 200


#  INPUT
def parse_numbers(text):
    result = []
    for tok in text.replace(",", " ").split():
        val = float(tok)
        result.append(int(val) if val.is_integer() else val)
    return result


def input_manual():
    while True:
        try:
            data = parse_numbers(input("Masukkan deret angka (pisah spasi/koma): "))
            if data:
                return data
            print("  Deret tidak boleh kosong.")
        except ValueError:
            print("  Input tidak valid, hanya angka yang diperbolehkan.")



#  ALGORITMA 1: TREE
class Node:
    def __init__(self, value=None):
        self.value = value
        self.children = []


def build_tree(arr, strict=True):
    """Root kosong; anak root = semua elemen. Anak sebuah node = elemen
    setelahnya yang nilainya lebih besar."""
    n = len(arr)

    def build(i):
        node = Node(arr[i])
        for j in range(i + 1, n):
            ok = arr[j] > arr[i] if strict else arr[j] >= arr[i]
            if ok:
                node.children.append(build(j))
        return node

    root = Node()
    root.children = [build(i) for i in range(n)]
    return root


def count_vertices_edges(root):
    v = e = 0
    stack = [root]
    while stack:
        node = stack.pop()
        v += 1
        e += len(node.children)
        stack.extend(node.children)
    return v, e


def all_paths(root):
    paths = []

    def dfs(node, path):
        if not node.children:
            paths.append(path[:])
            return
        for c in node.children:
            path.append(c.value)
            dfs(c, path)
            path.pop()

    dfs(root, [])
    return paths


def print_tree(node, prefix="", is_last=True, is_root=True):
    if is_root:
        print("(root)")
    else:
        print(prefix + ("└── " if is_last else "├── ") + str(node.value))
    new_prefix = prefix if is_root else prefix + ("    " if is_last else "│   ")
    for idx, c in enumerate(node.children):
        print_tree(c, new_prefix, idx == len(node.children) - 1, False)


def lis_tree(arr, strict=True):
    """Return (root, semua_LIS_terpanjang, jumlah_path)."""
    root = build_tree(arr, strict)
    paths = all_paths(root)
    best_len = max(len(p) for p in paths)
    best = [p for p in paths if len(p) == best_len]
    return root, best, len(paths)


#  ALGORITMA 2: DP
def lis_dp(arr, strict=True):
    n = len(arr)
    dp = [1] * n
    prev = [-1] * n
    for i in range(n):
        for j in range(i):
            ok = arr[j] < arr[i] if strict else arr[j] <= arr[i]
            if ok and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j
    k = max(range(n), key=lambda i: dp[i])
    seq = []
    while k != -1:
        seq.append(arr[k])
        k = prev[k]
    return seq[::-1], dp


def show_dp_table(arr, dp):
    w = max(len(str(x)) for x in arr + dp) + 2
    print("\n  Tabel DP (dp[i] = panjang LIS yang berakhir di elemen ke-i):")
    print("    i   :", "".join(str(i).rjust(w) for i in range(len(arr))))
    print("    arr :", "".join(str(x).rjust(w) for x in arr))
    print("    dp  :", "".join(str(x).rjust(w) for x in dp))


#  ALGORITMA 3: BINARY SEARCH
def lis_binary_search(arr, strict=True):
    find = bisect_left if strict else bisect_right
    tails, tails_idx = [], []
    prev = [-1] * len(arr)
    for i, x in enumerate(arr):
        pos = find(tails, x)
        if pos == len(tails):
            tails.append(x)
            tails_idx.append(i)
        else:
            tails[pos] = x
            tails_idx[pos] = i
        prev[i] = tails_idx[pos - 1] if pos > 0 else -1
    seq = []
    k = tails_idx[-1]
    while k != -1:
        seq.append(arr[k])
        k = prev[k]
    return seq[::-1]


# EKSEKUSI
def timed(func, *args):
    t0 = time.perf_counter()
    result = func(*args)
    return result, (time.perf_counter() - t0) * 1000


def run(arr, strict, algos, show_tree, show_dp, show_all, save):
    mode = "strictly increasing (<)" if strict else "non-decreasing (<=)"
    preview = arr if len(arr) <= 50 else str(arr[:50]) + " ..."
    print("\n" + "=" * 62)
    print(f"Deret : {preview}")
    print(f"Mode  : {mode}")
    lines = [f"Deret: {arr}", f"Mode: {mode}"]

    if "tree" in algos:
        print("\n[1] TREE")
        if len(arr) > MAX_N_TREE:
            print(f"  Dilewati: n = {len(arr)} > {MAX_N_TREE} (tree terlalu besar).")
        else:
            (root, best, n_paths), ms = timed(lis_tree, arr, strict)
            v, e = count_vertices_edges(root)
            print(f"  Tree    : {v} vertex, {e} edge -> e = v - 1 ? {e == v - 1} (Teorema 2-2)")
            if show_tree:
                if v <= MAX_PRINT_NODES:
                    print("  Struktur tree:")
                    print_tree(root)
                else:
                    print(f"  (Tree {v} node, terlalu besar untuk dicetak.)")
            print(f"  Jumlah path root-ke-leaf : {n_paths}")
            print(f"  Panjang LIS              : {len(best[0])}")
            print(f"  LIS                      : {best[0]}")
            if show_all:
                print(f"  Semua LIS terpanjang ({len(best)} buah):")
                for p in best:
                    print("    ", p)
            print(f"  Waktu                    : {ms:.4f} ms")
            lines.append(f"Tree: panjang {len(best[0])}, LIS {best[0]}")

    if "dp" in algos:
        print("\n[2] DYNAMIC PROGRAMMING  O(n^2)")
        if len(arr) > MAX_N_DP:
            print(f"  Dilewati: n = {len(arr)} > {MAX_N_DP} (terlalu lambat).")
        else:
            (seq, dp), ms = timed(lis_dp, arr, strict)
            print(f"  Panjang LIS : {len(seq)}")
            print(f"  LIS         : {seq}")
            print(f"  Waktu       : {ms:.4f} ms")
            if show_dp and len(arr) <= 25:
                show_dp_table(arr, dp)
            lines.append(f"DP: panjang {len(seq)}, LIS {seq}")

    if "bs" in algos:
        print("\n[3] BINARY SEARCH  O(n log n)")
        seq, ms = timed(lis_binary_search, arr, strict)
        print(f"  Panjang LIS : {len(seq)}")
        print(f"  LIS         : {seq}")
        print(f"  Waktu       : {ms:.4f} ms")
        lines.append(f"Binary Search: panjang {len(seq)}, LIS {seq}")

    print("\nCatatan: LIS tidak selalu unik, jadi isi subsequence tiap algoritma "
          "bisa berbeda, tetapi panjangnya selalu sama.")
    print("=" * 62)

    if save:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "hasil_lis.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        print("Hasil disimpan ke output/hasil_lis.txt")


# MAIN
def ask_yes_no(question):
    return input(question + " (y/n): ").strip().lower() == "y"


def choose_algorithms():
    print("\nPilih algoritma:")
    print(" 1. Tree (sesuai ilustrasi slide)")
    print(" 2. Dynamic Programming")
    print(" 3. Binary Search")
    print(" 4. Semua (bandingkan)")
    while True:
        c = input("Pilih: ").strip()
        if c == "1":
            return ["tree"]
        if c == "2":
            return ["dp"]
        if c == "3":
            return ["bs"]
        if c == "4":
            return ["tree", "dp", "bs"]
        print("Pilihan tidak valid.")


def main():
    print("=== Largest Monotonically Increasing Subsequence ===")
    while True:
        print("\nMenu:")
        print(" 1. Input manual")
        print(" 0. Keluar")
        choice = input("Pilih: ").strip()
        if choice == "0":
            print("Terima kasih!")
            break
        if choice == "1":
            arr = input_manual()
        else:
            print("Pilihan tidak valid.")
            continue

        strict = ask_yes_no("Strictly increasing? (n = boleh nilai sama)")
        algos = choose_algorithms()
        show_tree = "tree" in algos and ask_yes_no("Tampilkan struktur tree?")
        show_all = "tree" in algos and ask_yes_no("Tampilkan semua LIS terpanjang?")
        show_dp = "dp" in algos and ask_yes_no("Tampilkan tabel DP?")
        save = ask_yes_no("Simpan hasil ke file?")
        run(arr, strict, algos, show_tree, show_dp, show_all, save)


if __name__ == "__main__":
    main()
