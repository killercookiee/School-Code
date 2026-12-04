# F5 independent check (25 Nov 2026)

Build: check_chapter.sh F5 -> CHAPTER OK, 13 pages, no overfull boxes; pages with table, figures, ourlab box looked at.

## References
All 27 .bib entries (25 DOI, 2 arXiv: 2407.02553, 2509.09033) re-fetched with doi2bib.py and compared field by field (authors, title, journal, volume, pages, year): identical, no entry replaced. All \source{} labels (authors, year, journal, affiliations) agree with their entries.

## Claims checked against the source (local PDF full text unless noted)
- Havlicek: 5-qubit chip, qubits Q0,Q1, data "chosen so it can be classified with 100 %" (p.1, p.3); kernel 100 % sets I, II, 94.75 % set III, l=4 inset 100 % (Fig. 3 caption).
- Herrmann: N=7, 10 strings in S_M (main text, QCNN paragraph), 32,768 samples, "reaching 0.70 in the SPT phase", deviation from ideal 0.23 (QCNN) vs 0.34 (direct) (Fig. 4 discussion), CZ convolution layer (Fig. 3 caption).
- Huang 2022: up to 40 qubits, 1300 gates, two copies (abstract).
- Ren: ten transmons, 150 us, 99.94 %/99.4 %, MRI, 99 % (abstract).
- Pan: 96.0 %, 93.3 %, 94.8 %, backward process classical, reset of qubits (abstract, text).
- Agliardi: 87 % vs 80 % classical at 10 qubits (single instance), 80 %/33 % at 40 qubits, 80 % vs 83 % and 37 % at 156 qubits (abstract, intro, results).
- Johri: 11-qubit trap, up to 8 qubits, d qubits, d-1 gates, depth log d, 100 % synthetic (abstract, text). Rudolph: 171Yb+, 11-qubit IonQ, outperform comparable classical GANs (abstract). Zhu: 4 qubits of a 7-qubit trap, Bayesian vs particle swarm (text).
- Maring: 12 modes, 4 Hz, 99.6/93.8/86 %, Iris 0.92 train 0.95 test, gradient-free optimiser with error mitigation.
- Kornjaca: 108 qubits, "largest QML experiment to date", gradient-free, synthetic kernel advantage (abstract).
- Aaronson four caveats and "vanishes in the very first step"; McClean, Cerezo 2021 (global/local cost, O(log n)), Larocca (exponentially many shots), Cerezo 2025 (caveats), Huang 2021 (30 qubits, engineered data), Bausch (d=3,5, up to 11), Reuer (FPGA, sub-microsecond), Spagnolo (experiment + simulated reservoir), Huang 2025 (68 qubits, abstract via arXiv page), Cong (log N parameters, abstract via arXiv), Tang (abstract via arXiv), Suprano (abstract via APS page: coined quantum walk in OAM, fixed-basis measurement, no careful calibration).
- Lab link: all numbers (2.79 V, 0.27 mW, t50 = 0.12 +- 0.03 us, one of five devices switched, V_set 2.90 -> 2.67 V) agree with LAB_CONTEXT.md. Arithmetic redone: 1/0.01^2 = 10^4; 1/sqrt(32768) = 0.0055; 0.994^100 = exp(-0.602) = 0.55. All correct.
- Figures: three files exist and are legible; captions match (Herrmann Fig. 3 a/b, Pan Fig. 1 a-d). The own plot had no CREDITS.json entry: added.

## Changed
1. Herrmann: the text said the direct baseline reached 0.70 and that the QCNN had "higher fidelity". The paper says both measured outputs reach 0.70 and the average deviation from ideal is 0.23 (QCNN) vs 0.34 (direct). Text and notes/F5.json corrected.
2. Havlicek: "variational classifier reached 100 %" narrowed to the example test set (mean over 60 runs not read).
3. Cerezo 2025: caveat is "provably superpolynomial advantages", not "polynomial".
4. Bausch: "better than any previous decoder, machine-learned or not" overstated; the paper says "other state-of-the-art decoders" (tensor network, matching). Fixed in takeaways, source block and Q&A.
5. Ourlab sentence: "cycle-to-cycle spread of the threshold" is not what we measured (V_set drifted 2.90 -> 2.67 V over four loops); reworded.
6. CREDITS.json entry for F5_qubits_vs_year.png.

## Doubtful (do not rely on)
- Huang 2025 generative advantage (preprint, abstract only; "provable" claims unverified).
- Kornjaca 108-qubit claims (preprint; "largest QML experiment" is the authors' own claim).
- "No experiment beats well-tuned classical models" is an absence claim: true of the sources read, not proven for all literature.
- Rudolph "outperforms comparable classical GANs": authors' metrics, small baselines.
- Spagnolo and Suprano details were read from abstracts / first pages only; Giovannetti, Bravo not opened in full (statements are generic and match the known abstracts but were not re-read here).
- The statement that the QuEra reservoir is "exactly what a VO2 oscillator reservoir would do" is an analogy, not a result.

## Doubts raised in proofreading

- Takeaway 80 % / 83 % / 37 % (156 qubits) vs source paragraph 80 % / 33 % (EV data, 40+ qubits): checked in agliardi2025mitigating abstract (p. 1): both pairs are there; the takeaway quotes the 156-qubit (synthetic) case correctly. Not an error, unchanged.
- Estimate 2: 0.994^100 = e^-0.602 = 0.55 correct; F2 = 99.4 % confirmed in ren2022experimental p. 1; the text already calls it rough. Not an error, unchanged.
- "one in five switched below 4 V": our own Task-2 result (LAB_CONTEXT: four of five devices did not switch up to 4 V, R5C5 did). Correct, no citation needed; unchanged.
- (F4 items) see F4_check.md.
