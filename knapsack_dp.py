# =========================================================
# 0/1 KNAPSACK — DYNAMIC PROGRAMMING (DP)
# Kasus: 10 item langka (berat, nilai), kapasitas W = 55 kg
# Output: nilai maksimum, daftar item terpilih, total berat
# =========================================================

from __future__ import annotations
from typing import List, Dict, Tuple


def knapsack_01_dp(items: List[Dict[str, int]], W: int) -> Tuple[int, List[Dict[str, int]], int]:
    """
    items: list of dict -> {"name": str, "w": int, "v": int}
    W: capacity (int)
    return: (max_value, chosen_items, total_weight)
    """
    n = len(items)

    # dp[i][cap] = nilai maksimum menggunakan i item pertama pada kapasitas cap
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    keep = [[False] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w_i = items[i - 1]["w"]
        v_i = items[i - 1]["v"]
        for cap in range(W + 1):
            # opsi 1: tidak ambil item i
            dp[i][cap] = dp[i - 1][cap]

            # opsi 2: ambil item i (jika muat)
            if w_i <= cap:
                cand = dp[i - 1][cap - w_i] + v_i
                if cand > dp[i][cap]:
                    dp[i][cap] = cand
                    keep[i][cap] = True

    # Rekonstruksi item terpilih (penelusuran balik / backtracking pada tabel dp)
    cap = W
    chosen: List[Dict[str, int]] = []
    for i in range(n, 0, -1):
        if keep[i][cap]:
            chosen.append(items[i - 1])
            cap -= items[i - 1]["w"]
    chosen.reverse()

    total_weight = sum(x["w"] for x in chosen)
    max_value = dp[n][W]
    return max_value, chosen, total_weight


def main() -> None:
    items = [
        {"name": "Portable DNA Sequencer Mini", "w": 9,  "v": 48},
        {"name": "Thermal Drone Sensor Module", "w": 7,  "v": 42},
        {"name": "LiDAR Mapping Unit Compact",  "w": 14, "v": 65},
        {"name": "Quantum Random Number Generator", "w": 6, "v": 38},
        {"name": "Underwater Acoustic Recorder", "w": 11, "v": 52},
        {"name": "Hyperspectral Camera Core", "w": 18, "v": 75},
        {"name": "Soil Microbiome Analyzer", "w": 10, "v": 50},
        {"name": "Atmospheric Gas Sampler Nano", "w": 5, "v": 30},
        {"name": "Wildlife GPS Collar Prototype", "w": 8, "v": 45},
        {"name": "Edge-AI Inference Accelerator", "w": 12, "v": 60},
    ]

    W = 55
    max_value, chosen, total_weight = knapsack_01_dp(items, W)

    print("=== HASIL 0/1 KNAPSACK (DP) ===")
    print(f"Kapasitas (W)       : {W} kg")
    print(f"Nilai maksimum      : {max_value}")
    print(f"Total berat terpilih: {total_weight} kg")
    print("\nDaftar item terpilih:")
    for i, it in enumerate(chosen, 1):
        print(f"{i}. {it['name']} (w={it['w']}, v={it['v']})")


if __name__ == "__main__":
    main()
