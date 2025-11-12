import hashlib, random, numpy as np, matplotlib.pyplot as plt

def hash_bin(x): return bin(int(hashlib.sha1(str(x).encode()).hexdigest(), 16))[2:]
def r1_pos(b): return b[::-1].find('1')

def flajolet_martin(stream, h=16):
    max_zeros = [0]*h
    for e in stream:
        for i in range(h):
            r = r1_pos(hash_bin(str(i)+str(e)))
            max_zeros[i] = max(max_zeros[i], r)
    return int(np.mean([2**r for r in max_zeros]))

def fm_run(stream, runs=5, h=16):
    return int(np.median([flajolet_martin(stream, h) for _ in range(runs)]))

if __name__ == "__main__":
    stream = [random.randint(1, 10000) for _ in range(10000)]
    true_c, est_c = len(set(stream)), fm_run(stream)
    print(f"True: {true_c}, FM Estimate: {est_c}, Error: {abs(true_c-est_c)/true_c*100:.2f}%")

    sizes = [1000, 2000, 4000, 6000, 8000, 10000]
    true_counts = [len(set(stream[:n])) for n in sizes]
    est_counts = [fm_run(stream[:n]) for n in sizes]

    plt.plot(sizes, true_counts, 'o-', label='True Count')
    plt.plot(sizes, est_counts, 's--', label='FM Estimate')
    plt.title("Flajolet-Martin Algorithm Experiment")
    plt.xlabel("Stream Size"); plt.ylabel("Distinct Elements")
    plt.legend(); plt.grid(True); plt.show()
