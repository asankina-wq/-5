N, K, M = map(int, input().split())
forward = (M - K) % N - 1
backward = (K - M) % N - 1
min_stations = min(forward, backward)
print(min_stations)