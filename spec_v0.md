# FFT fellowship: spec v0 (edit it, it is yours)

| Item | Starting value | Your decision |
|---|---|---|
| Transform | 1024-point complex FFT, radix-2 DIT | |
| Sample rate | 39 062.5 Hz (2.5 MHz PDM clock / 64) | |
| Input format | signed 16-bit, Q1.15 | |
| Twiddle format | signed 16-bit, Q1.15, 512-entry ROM | |
| Internal / output | 16-bit complex, scale by 1/2 each stage | |
| Architecture | one butterfly, in-place, block RAM | |
| Butterflies per FFT | 512 x 10 = 5120 | |
| Clock | 100 MHz | |
| Frame period | 1024 / 39 062.5 = 26.2 ms | |

Questions to answer in writing by the end of day 1:
1. How many cycles does one FFT take, and how much of the 26.2 ms frame is that?
2. Why scale by 1/2 per stage? What happens to a full-scale input without it?
3. Which operations map to DSP slices, and which memories to block RAM?
