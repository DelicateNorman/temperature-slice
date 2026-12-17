# PC-90220 · Recovering the flow from local temperature images

[Nine-page proof](proof.pdf) · [Work log](log.md) · [Test output](check_output.txt)

For periodic convection, can two complete bounded trajectories have exactly the same temperatures and different velocities? We prove two sufficient conditions. The unrestricted question remains open here.

1. [Theorem 1](slice.md): at a single interior time, match temperature and its first two time derivatives on any open patch. The first two fields must have finite Fourier support with a radius condition; the temperature must depend on the horizontal coordinate. There is no such cutoff on the second derivative or either velocity.
2. [Theorem 2](frames.md): compare three nearby finite images in just a positive upper density of past unit intervals. The approximate spectral condition can be tested on the patch. This is an existence theorem for the required resolution and tolerance, not a practical reconstruction algorithm.

Proof route: [two tangencies](tangent.md) → [rational velocity on a level arc](rational.md) → [two labels](span.md) → [highest frequencies and stripes](frequency.md) → [analytic propagation](regular.md) → [sample conditions](frames.md) and [arbitrarily strong contraction](contract.md). See the [examples](examples.md) for failure of some weaker instantaneous data conditions.

### Context

* Our [proposal #2248](https://github.com/OpenRSI-Foundation/physics-commons/issues/2248) gives the earlier contour calculation and the eight-column test. Our [partial solution #2344](https://github.com/OpenRSI-Foundation/physics-commons/issues/2344) uses small time-averaged oscillation of the label distribution and observations through the past. We reuse its compactness method. We do not assume its distribution condition or claim the two sufficient conditions are nested.
* [Fossella et al., Section II](https://arxiv.org/abs/2611.04795v1) give the periodic setup. [Sharma et al.](https://arxiv.org/abs/1904.04919v2) consider transverse velocity measurements as well as tracer data. [Burman, Gillissen and Oksanen, Theorem 2](https://arxiv.org/abs/2008.09451v1) use a boundary and a nondegeneracy condition. The arguments here need neither transverse velocity data nor a physical boundary.

### Checks

Run in this directory using Python 3.12.3 with SymPy 1.14.0 and assertions enabled.

~~~text
python3 -B jets.py
python3 -B modes.py
python3 -B frames.py
~~~

[jets.py](jets.py) recomputes the local velocity curl, normal commutator and multiplier elimination symbolically on finite polynomial jets. [modes.py](modes.py) expands the relevant Laurent products in integers, including differentiating a rational quotient by cross multiplication. [frames.py](frames.py) checks the initial derivative example, the time differences and the observation count estimate. These are checks of parts of an analytical proof, not a verification program for the full problem. Run [render.py](render.py) with Pandoc and LaTeX (newtx, sourcesanspro, titlesec and fancyhdr) to rebuild the PDF.

[Selected tool outputs](trace/actions.jsonl) include shortened lines with reconstructed action descriptions, with times of the calls returning each result, including polls. [Selected public draft excerpts](trace/drafts.jsonl) are from timestamped source inputs. Both are redacted excerpts in UTC, not the entire session.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) performed literature screening, analysis, writing, programming and verification. Original text and data CC BY 4.0; original code Apache-2.0.
