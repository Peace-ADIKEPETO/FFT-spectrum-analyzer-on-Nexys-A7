"""Day 1 golden model: 1024-point FFT reference, test signals, error metrics.

Day 1: my_fft() below is the reference radix-2 DIT FFT (bit reversal + 10 butterfly
stages). Read it, re-derive it on paper, then check it against NumPy.
"""
import numpy as np

N = 1024
FS = 2.5e6 / 64          # 39062.5 Hz: PDM clock 2.5 MHz decimated by 64
BIN_HZ = FS / N          # about 38.15 Hz per bin


def make_test_signal(bins=(26, 131), amps=(0.5, 0.25), n=N):
    """Sum of tones placed exactly on FFT bin centres (no spectral leakage)."""
    t = np.arange(n)
    x = np.zeros(n)
    for k, a in zip(bins, amps):
        x += a * np.sin(2 * np.pi * k * t / n)
    return x


def to_q15(x):
    """Quantise to signed 16-bit Q1.15 integers (saturating)."""
    return np.clip(np.round(x * 32768), -32768, 32767).astype(np.int32)


def sqnr_db(reference, test):
    """Signal-to-quantisation-noise ratio of test versus reference, in dB."""
    reference = np.asarray(reference, dtype=complex)
    test = np.asarray(test, dtype=complex)
    noise = np.sum(np.abs(reference - test) ** 2)
    signal = np.sum(np.abs(reference) ** 2)
    return 10 * np.log10(signal / noise)


def bit_reverse_indices(n):
    """Index i maps to i with its log2(n) bits reversed (e.g. 001 -> 100)."""
    bits = n.bit_length() - 1
    return [int(format(i, f"0{bits}b")[::-1], 2) for i in range(n)]


def my_fft(x):
    """Radix-2 decimation-in-time FFT, iterative and in place.

    The loops mirror the hardware: stage loop, group loop, butterfly loop.
    """
    n = len(x)
    assert n & (n - 1) == 0, "length must be a power of two"
    a = np.asarray(x, dtype=complex)[bit_reverse_indices(n)]

    size = 2                                   # span of one group at this stage
    while size <= n:                           # log2(n) stages
        half = size // 2
        w = np.exp(-2j * np.pi * np.arange(half) / size)   # twiddle factors
        for start in range(0, n, size):        # each group of `size` points
            for k in range(half):              # each butterfly in the group
                u = a[start + k]
                t = w[k] * a[start + k + half]
                a[start + k] = u + t
                a[start + k + half] = u - t
        size *= 2
    return a


if __name__ == "__main__":
    x = make_test_signal()
    ref = np.fft.fft(x)
    try:
        mine = my_fft(x)
        print("max abs error vs NumPy:", np.max(np.abs(mine - ref)))
        assert np.allclose(mine, ref, atol=1e-9), "FFT does not match NumPy"
        print("PASS")
    except NotImplementedError as e:
        print("Not done yet:", e)
