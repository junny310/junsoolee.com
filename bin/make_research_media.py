#!/usr/bin/env python3
"""Generate the animated figures used on the research project pages.

    python3 bin/make_research_media.py [name ...]     # default: all

Every animation is a small self-contained simulation of the idea described on
its page. `grid` additionally needs the 20-bus GIC model of the AIAA SciTech
2027 paper: set GIC_CODE to the folder that holds gic20bus.py/run_gic20bus.py.
Each GIF gets a "-still.png" companion (last or most telling frame), served to
readers who ask their system for reduced motion.
"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Wedge
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img", "research")
BL, VE, GR, PU, OR, SK, GY = "#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#777777"
SERIES = [BL, VE, GR, PU, OR, SK]
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 12, "mathtext.fontset": "cm", "axes.linewidth": 0.8})


def render(name, fig, update, n, ms=80, still=-1, hold=1500, colors=96):
    frames = []
    for k in range(n):
        update(k)
        fig.canvas.draw()
        frames.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy()))
    frames[still].save(os.path.join(OUT, name + "-still.png"), optimize=True)
    pal = frames[still].quantize(colors, method=Image.Quantize.MEDIANCUT)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    path = os.path.join(OUT, name + ".gif")
    q[0].save(path, save_all=True, append_images=q[1:], loop=0, optimize=True,
              duration=[ms] * (n - 1) + [hold])
    plt.close(fig)
    return f"{name}: {n} frames, {os.path.getsize(path)/1024:.0f} KB"


def semistability():
    """Two-agent phase plane and a six-agent network, both under averaging consensus."""
    a, b, N = 0.055, 0.03, 60
    s = np.linspace(0, 2 * np.pi, 14, endpoint=False) + 0.2
    X = np.zeros((N, len(s), 2)); X[0] = np.c_[2.6 * np.cos(s), 2.6 * np.sin(s)]
    for k in range(N - 1):
        d = X[k, :, 1] - X[k, :, 0]
        X[k + 1, :, 0] = X[k, :, 0] + a * d; X[k + 1, :, 1] = X[k, :, 1] - b * d
    A = np.zeros((6, 6))
    for i, j in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (1, 4)]: A[i, j] = A[j, i] = 1
    P = np.eye(6) - 0.09 * (np.diag(A.sum(1)) - A)
    runs = []
    for x0 in ([3, 1.2, 2.4, 0.4, 1.9, 2.7], [-0.5, -2.6, -1.2, -3, -0.9, -2.0]):
        z = [np.array(x0, float)]
        for _ in range(N - 1): z.append(P @ z[-1])
        runs.append(np.array(z))
    fig, (p, q) = plt.subplots(1, 2, figsize=(7.6, 3.7), dpi=100, layout="constrained")
    p.plot([-3, 3], [-3, 3], color="k", lw=2.5); p.text(-0.2, -1.0, "equilibria", rotation=45, ha="center", va="center", bbox=dict(fc="w", ec="none", pad=1))
    p.set(xlim=(-3, 3), ylim=(-3, 3), xlabel="$x_1$", ylabel="$x_2$", title="Each start picks its own equilibrium", aspect="equal")
    q.set(xlim=(0, N - 1), ylim=(-3.3, 3.3), xlabel="step $k$", ylabel="agent states", title="Six-agent consensus, two starts")
    tr = [p.plot([], [], color=BL, lw=1.1)[0] for _ in s]
    dt, = p.plot([], [], "o", color=VE, ms=6)
    ln = [[q.plot([], [], color=c, lw=1.5)[0] for _ in range(6)] for c in (BL, VE)]
    def up(k):
        for i, t in enumerate(tr): t.set_data(X[:k + 1, i, 0], X[:k + 1, i, 1])
        dt.set_data(X[k, :, 0], X[k, :, 1])
        for r, L in zip(runs, ln):
            for i, l in enumerate(L): l.set_data(np.arange(k + 1), r[:k + 1, i])
    return render("semistability", fig, up, N)


def stochastic():
    """Consensus with random communication noise that scales with the disagreement."""
    rng = np.random.default_rng(4); N = 70
    A = np.ones((5, 5)) - np.eye(5); A[0, 3] = A[3, 0] = A[1, 4] = A[4, 1] = 0
    x0 = np.array([4, 2.6, 1, -0.7, -2.4])
    sims = []
    for _ in range(40):
        z = [x0.copy()]
        for _ in range(N - 1):
            x = z[-1]; D = x[None, :] - x[:, None]
            z.append(x + 0.05 * (A * D * (1 + 2.2 * rng.standard_normal((5, 5)))).sum(1))
        sims.append(z)
    Z = np.array(sims); show = [0, 1, 2]
    fig, (p, q) = plt.subplots(1, 2, figsize=(7.6, 3.6), dpi=100, layout="constrained", gridspec_kw={"width_ratios": [2, 1]}, sharey=True)
    p.set(xlim=(0, N - 1), ylim=(-3, 4.6), xlabel="step $k$", ylabel="agent states", title="Same start, three noise realizations")
    q.set(xlabel="runs", title="Consensus value, 40 runs", xlim=(0, 14))
    L = [[p.plot([], [], color=c, lw=1.3)[0] for _ in range(5)] for c in (BL, VE, GR)]
    bins = np.linspace(-3, 4.6, 26); bars = q.barh((bins[1:] + bins[:-1]) / 2, np.zeros(25), height=0.27, color=GY)
    def up(k):
        for r, l in zip(show, L):
            for i in range(5): l[i].set_data(np.arange(k + 1), Z[r, :k + 1, i])
        for h, b in zip(np.histogram(Z[:, k].mean(1), bins)[0], bars): b.set_width(h)
    return render("stochastic-consensus", fig, up, N)


def finitetime():
    """x' = -x, x' = -|x|^.5 sgn x, x' = -(|x|^.5 + |x|^2) sgn x from three starts."""
    laws = [("Asymptotic", lambda x: x, "never exactly reaches 0"),
            ("Finite time", lambda x: 0.9 * x ** 0.5, "arrival time grows with the start"),
            ("Fixed time", lambda x: 0.9 * (x ** 0.5 + x ** 2), "one deadline for every start")]
    x0s, T, dt, N = [1, 10, 100], 6.0, 2e-4, 70
    from math import pi, sqrt
    tmax = (1 / 0.9) * 4 * pi / (3 * sqrt(3))     # integral of 1/(x^.5+x^2) over (0,inf)
    t = np.arange(0, T, dt); sol = []
    for _, f, _ in laws:
        x = np.array(x0s, float); h = np.empty((len(t), 3))
        for i in range(len(t)): h[i] = x; x = np.maximum(x - dt * f(x), 0)
        h[h < 1e-5] = 0
        sol.append(h)
    fig, ax = plt.subplots(1, 3, figsize=(8.4, 3.3), dpi=100, layout="constrained", sharey=True)
    L, D = [], []
    for a, (n, _, s) in zip(ax, laws):
        a.set_yscale("symlog", linthresh=0.01); a.set(xlim=(0, T), ylim=(-0.002, 200), title=n)
        a.set_xlabel("time\n" + s); a.axhline(0, color="k", lw=0.8)
        a.set_yticks([0, 0.01, 0.1, 1, 10, 100], ["0", "0.01", "0.1", "1", "10", "100"])
        L.append([a.plot([], [], color=c, lw=2)[0] for c in (BL, GR, VE)])
        D.append([a.plot([], [], "o", color=c, ms=6, clip_on=False)[0] for c in (BL, GR, VE)])
    ax[0].set_ylabel("$|x|$ (log scale near 0)")
    ax[2].axvline(tmax, color="k", ls="--", lw=1); ax[2].text(tmax + 0.1, 40, "deadline")
    def up(k):
        m = int((k + 1) / N * (len(t) - 1))
        for h, l, d in zip(sol, L, D):
            for j in range(3):
                l[j].set_data(t[:m:60], h[:m:60, j]); d[j].set_data([t[m]], [h[m, j]])
    return render("finite-fixed-time", fig, up, N)


def discretization():
    """Forward Euler versus the exact scheme for the exponential predefined-time law (L-CSS 2026)."""
    p_, g, h, N = 0.75, 0.625, 0.1, 40
    euler = lambda x: x - np.sign(x) * h * g * np.exp(abs(x) ** p_) * abs(x) ** (1 - p_) if x else 0.0
    def exact(x):
        r = np.exp(-abs(x) ** p_) + h * g * p_
        return np.sign(x) * (-np.log(r)) ** (1 / p_) if x and r < 1 else 0.0
    E, X = [4.0], [4.0]
    for _ in range(N - 1): E.append(euler(E[-1])); X.append(exact(X[-1]))
    E, X = np.array(E), np.array(X); ks = np.arange(N)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.8, 3.5), dpi=100, layout="constrained")
    a.set(xlim=(0, N - 1), ylim=(-0.6, 4.3), xlabel="step $k$", ylabel="$x_k$", title="Both look fine from afar")
    b.set(xlim=(0, N - 1), ylim=(-0.03, 0.03), xlabel="step $k$", title="Zoomed in near zero")
    for q in (a, b): q.axhline(0, color="k", lw=0.8)
    le = [q.plot([], [], "-o", color=VE, ms=4, lw=1.1, label="forward Euler")[0] for q in (a, b)]
    lx = [q.plot([], [], "-s", color=BL, ms=4, lw=1.1, label="exact discretization")[0] for q in (a, b)]
    a.legend(frameon=False)
    def up(k):
        for l in le: l.set_data(ks[:k + 1], E[:k + 1])
        for l in lx: l.set_data(ks[:k + 1], X[:k + 1])
    return render("discretization", fig, up, N, ms=130)


def nontangency():
    """Three ways to approach the line of equilibria y = 0."""
    N, F, h = 6000, 70, 0.12
    cases = [("Crosses at an angle", lambda y: (0.8 * y ** 2, y ** 2), "converges: nontangency test"),
             ("Tangent, finite length", lambda y: (0.9 * y ** 1.3, y ** 1.5), "converges: arc-length test"),
             ("Tangent, endless length", lambda y: (0.42 * y, y ** 2), "keeps drifting: neither applies")]
    idx = np.unique(np.r_[0, np.geomspace(1, N - 1, F - 1).astype(int)])
    fig, ax = plt.subplots(1, 3, figsize=(8.6, 3.2), dpi=100, layout="constrained", sharey=True)
    data, L, D = [], [], []
    for a, (n, f, s) in zip(ax, cases):
        P = np.zeros((N, 4, 2)); P[0] = np.c_[[-2.6, -1.9, -1.2, -0.5], [1, 1, 1, 1]]
        for k in range(N - 1):
            y = P[k, :, 1]; dx, dy = f(y); P[k + 1] = np.c_[P[k, :, 0] + h * dx, y - h * dy]
        data.append(P); a.axhline(0, color="k", lw=3)
        a.set(xlim=(-2.8, 3.2), ylim=(-0.08, 1.1), title=n, xlabel=s, xticks=[], yticks=[])
        L.append([a.plot([], [], color=BL, lw=1.3)[0] for _ in range(4)]); D.append(a.plot([], [], "o", color=VE, ms=6)[0])
    ax[0].set_ylabel("distance to equilibria")
    def up(k):
        m = idx[min(k, len(idx) - 1)]
        for P, l, d in zip(data, L, D):
            for i in range(4): l[i].set_data(P[:m + 1, i, 0], P[:m + 1, i, 1])
            d.set_data(P[m, :, 0], P[m, :, 1])
    return render("nontangency-arclength", fig, up, len(idx))


def tether():
    """Planar varying-length pendulum of RTMUAV-Bench v0.1 (sim_hover_reel_envelope.py): one gusty reel-out."""
    g, rho, mv, mp, kp, kd = 9.81, 1.225, 5.0, 1.0, 6.0, 5.0
    L0, LF, VR, CdA, sig, DT, TE = 0.5, 6.0, 0.55, 0.060, 2.0, 0.004, 18.0
    rng = np.random.default_rng(11)
    fr = np.logspace(np.log10(0.05), np.log10(1.5), 8); am = 1 / np.sqrt(1 + (fr / 0.3) ** 2); am /= np.sqrt(0.5 * (am ** 2).sum())
    ph = rng.uniform(0, 2 * np.pi, 8)
    wind = lambda t: sig * (0.3 + (am * np.sin(2 * np.pi * fr * t + ph)).sum())
    def reel(t):
        tr = 0.5; t1 = tr + (LF - L0 - VR * tr) / VR; t2 = t1 + tr; a = VR / tr
        if t < tr: return L0 + 0.5 * a * t * t, a * t, a
        if t < t1: return L0 + 0.5 * a * tr * tr + VR * (t - tr), VR, 0.0
        if t < t2:
            d = t - t1; return L0 + 0.5 * a * tr * tr + VR * (t1 - tr) + VR * d - 0.5 * a * d * d, VR - a * d, -a
        return LF, 0.0, 0.0
    def f(t, S):
        x, z, vx, vz, th, om = S; l, ld, ldd = reel(t); s, c = np.sin(th), np.cos(th)
        rx, rz = wind(t) - (vx + ld * s + l * om * c), -(vz - ld * c + l * om * s); vm = np.hypot(rx, rz)
        Fdx, Fdz = 0.5 * rho * CdA * vm * rx, 0.5 * rho * CdA * vm * rz
        Fx, Fz = mv * (-kp * x - kd * vx), mv * (-kp * z - kd * vz) + (mv + mp) * g
        T = max(0, (g * c - ldd + l * om * om + (Fdx * s - Fdz * c) / mp - (s * Fx - c * (Fz - mv * g)) / mv) / (1 / mv + 1 / mp))
        ax, az = (Fx + s * T) / mv, (Fz - mv * g - c * T) / mv
        return np.array([vx, vz, ax, az, om, ((Fdx * c + Fdz * s) / mp - g * s - 2 * ld * om - c * ax - s * az) / l])
    ts = np.arange(0, TE, DT); H = np.empty((len(ts), 4)); S = np.zeros(6)
    for i, t in enumerate(ts):
        l = reel(t)[0]; H[i] = S[0], S[1], S[0] + l * np.sin(S[4]), S[1] - l * np.cos(S[4])
        k1 = f(t, S); k2 = f(t + DT / 2, S + DT / 2 * k1); k3 = f(t + DT / 2, S + DT / 2 * k2); k4 = f(t + DT, S + DT * k3)
        S = S + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    Ls = np.array([reel(t)[0] for t in ts])
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 4.3), dpi=100, layout="constrained", gridspec_kw={"width_ratios": [1, 1.25]})
    a.set(xlim=(-1.9, 1.9), ylim=(-6.7, 0.7), aspect="equal", xlabel="lateral position (m)", ylabel="height (m)", title="Reeling out in gusty wind")
    b.set(xlim=(0, TE), ylim=(-1.05 * abs(H[:, 2]).max(), 1.05 * abs(H[:, 2]).max()), xlabel="time (s)", ylabel="payload swing (m)", title="Longer tether, larger swing")
    b.axhline(0, color="k", lw=0.8)
    te, = a.plot([], [], color="k", lw=1.4); body, = a.plot([], [], color=BL, lw=5, solid_capstyle="round")
    ro, = a.plot([], [], color=GY, lw=2.2); pl, = a.plot([], [], "s", color=VE, ms=11); tr, = a.plot([], [], color=VE, lw=0.8, alpha=0.6)
    sw, = b.plot([], [], color=VE, lw=1.6); tx = b.text(0.03, 0.94, "", transform=b.transAxes)
    N = 90
    def up(k):
        m = int((k + 1) / N * (len(ts) - 1)); x, z, px, pz = H[m]
        te.set_data([x, px], [z, pz]); body.set_data([x - 0.3, x + 0.3], [z, z]); pl.set_data([px], [pz])
        ro.set_data([x - .5, x - .15, np.nan, x + .15, x + .5], [z + .22, z + .22, np.nan, z + .22, z + .22])
        i0 = max(0, m - 500); tr.set_data(H[i0:m, 2], H[i0:m, 3]); sw.set_data(ts[:m:10], H[:m:10, 2]); tx.set_text(f"tether length {Ls[m]:.1f} m")
    return render("tether-reelout", fig, up, N)


def slack():
    """Taut-slack-taut transition, sim_slack_demo.py of RTMUAV-Bench v0.1."""
    g, rho, mv, mp, kp, kd, K, C, CdA, DT, TE = 9.81, 1.225, 5.0, 1.0, 6.0, 5.0, 1500.0, 30.0, 0.012, 2e-4, 2.4
    def reel(t):
        t0, a, v = 0.4, 15.0, 3.0; t1 = t0 + v / a; t2 = t1 + 0.25; t3 = t2 + v / a; A = 0.5 * a * (t1 - t0) ** 2
        if t < t0: return 2.0, 0.0
        if t < t1: return 2 + 0.5 * a * (t - t0) ** 2, a * (t - t0)
        if t < t2: return 2 + A + v * (t - t1), v
        if t < t3: d = t - t2; return 2 + A + v * (t2 - t1) + v * d - 0.5 * a * d * d, v - a * d
        return 2 + A + v * (t2 - t1) + v * (t3 - t2) - 0.5 * a * (t3 - t2) ** 2, 0.0
    def f(t, s):
        xv, zv, vxv, vzv, xp, zp, vxp, vzp = s; l, ld = reel(t); dx, dz = xp - xv, zp - zv; r = np.hypot(dx, dz)
        qx, qz = dx / r, dz / r; T = max(0.0, K * (r - l) + C * (qx * (vxp - vxv) + qz * (vzp - vzv) - ld))
        Fx = mv * (-kp * xv - kd * vxv); Fz = mv * (-kp * zv - kd * vzv) + (mv + mp) * g; vm = np.hypot(vxp, vzp)
        return np.array([vxv, vzv, (Fx + T * qx) / mv, (Fz - mv * g + T * qz) / mv, vxp, vzp,
                         (-T * qx - 0.5 * rho * CdA * vm * vxp) / mp, (-T * qz - 0.5 * rho * CdA * vm * vzp) / mp - g]), T, l
    s = np.array([0, 0, 0, 0, 0.02, -2.0, 0, 0]); ts = np.arange(0, TE, DT); O = np.empty((len(ts), 6))
    for i, t in enumerate(ts):
        a, T, l = f(t, s); b = f(t + DT / 2, s + DT / 2 * a)[0]; c = f(t + DT / 2, s + DT / 2 * b)[0]; d = f(t + DT, s + DT * c)[0]
        O[i] = T, l, s[0], s[1], s[4], s[5]; s = s + DT / 6 * (a + 2 * b + 2 * c + d)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.8), dpi=100, layout="constrained", gridspec_kw={"width_ratios": [1, 1.6]})
    a.set(xlim=(-1.2, 1.2), ylim=(-3.7, 0.6), aspect="equal", xticks=[], ylabel="height (m)", title="Fast reel-out")
    b.set(xlim=(0, TE), ylim=(0, 5.8), xlabel="time (s)", ylabel="tension / payload weight", title="Slack, then snap")
    b.axhline(1, color=GY, ls=":", lw=1)
    te, = a.plot([], [], lw=1.6); body, = a.plot([-.3, .3], [0, 0], color=BL, lw=5, solid_capstyle="round"); pl, = a.plot([], [], "s", color=VE, ms=11)
    lab = a.text(0.35, -1.6, ""); ln, = b.plot([], [], color="k", lw=1.6)
    N = 80; w = np.linspace(-1, 1, 40)
    def up(k):
        m = int((k + 1) / N * (len(ts) - 1)); T, l, xv, zv, xp, zp = O[m]; r = np.hypot(xp - xv, zp - zv); sl = T < 1e-6
        sag = 0.6 * np.sqrt(max(l * l - r * r, 0)) if sl else 0.0
        te.set_data(xv + (xp - xv) * (w + 1) / 2 + sag * np.sin(np.pi * (w + 1)) * 0.6, zv + (zp - zv) * (w + 1) / 2); te.set_color(OR if sl else "k")
        body.set_ydata([zv, zv]); pl.set_data([xp], [zp]); lab.set_text("slack" if sl else "taut"); lab.set_color(OR if sl else "k")
        ln.set_data(ts[:m:10], O[:m:10, 0] / (mp * g))
    return render("tether-slack", fig, up, N, ms=90)


def odmr():
    """Eight ODMR dips from the four NV axes as the applied field grows, then rotates (linear Zeeman model)."""
    D, gam, G = 2870.0, 28.025, 5.0
    ax4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3); f = np.linspace(2740, 3000, 1400)
    N = 96
    def field(k):
        if k < 36: B, ph = 4.0 * k / 35, 0.0
        else: B, ph = 4.0, 2 * np.pi * (k - 36) / (N - 37)
        u = np.array([0.78 * np.cos(0.42 + ph), 0.78 * np.sin(0.42 + ph), 0.6]); return B * u / np.linalg.norm(u), B
    fig = plt.figure(figsize=(7.8, 3.6), dpi=100, layout="constrained"); gs = fig.add_gridspec(1, 2, width_ratios=[1, 1.9])
    a = fig.add_subplot(gs[0], projection="3d"); b = fig.add_subplot(gs[1]); cols = [BL, VE, GR, PU]
    a.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-1, 1)); a.set_axis_off(); a.set_title("Field and four NV axes"); a.view_init(18, 35)
    for v, c in zip(ax4, cols): a.plot(*np.c_[-0.95 * v, 0.95 * v], color=c, lw=3)
    arr, = a.plot([], [], [], color="k", lw=3); tip, = a.plot([], [], [], "o", color="k", ms=7)
    b.set(xlim=(2740, 3000), ylim=(0.85, 1.006), xlabel="microwave frequency (MHz)", ylabel="normalized fluorescence", title="Dips move with field strength and direction")
    ln, = b.plot([], [], color="k", lw=1.5); mk = [b.plot([], [], "v", color=c, ms=7)[0] for c in cols]; tx = b.text(0.02, 0.05, "", transform=b.transAxes)
    def up(k):
        Bv, B = field(k); y = np.ones_like(f)
        for v, m in zip(ax4, mk):
            d = gam * abs(Bv @ v)
            for c in (D - d, D + d): y -= 0.018 * G ** 2 / ((f - c) ** 2 + G ** 2)
            m.set_data([D - d, D + d], [1.001, 1.001])
        ln.set_data(f, y); q = Bv / 4.0 * 1.05
        arr.set_data_3d([0, q[0]], [0, q[1]], [0, q[2]]); tip.set_data_3d([q[0]], [q[1]], [q[2]]); tx.set_text(f"|B| = {B:.1f} mT")
    return render("nv-odmr", fig, up, N, still=36, hold=900)


def grid():
    """Storm-time GIC on the 20-bus test case, using the model and synthetic field of the SciTech 2027 paper."""
    sys.path.insert(0, os.environ["GIC_CODE"]); import gic20bus as g, run_gic20bus as r
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 11})
    net = g.Network(); t, BN, BE = r.synthetic_field(); tm = t / 60; EN, EE = r.geoelectric(BE), -r.geoelectric(BN)
    sub = {s: v @ np.vstack([EN, EE]) for s, v in net.substation_gic().items()}
    fig = plt.figure(figsize=(7.9, 4.0), dpi=100, layout="constrained"); gs = fig.add_gridspec(2, 2, width_ratios=[1.35, 1])
    a = fig.add_subplot(gs[:, 0]); b = fig.add_subplot(gs[0, 1]); c = fig.add_subplot(gs[1, 1], sharex=b)
    for f_, to, _ in g.LINES:
        s1, s2 = g.SUBS[g.BUS_SUB[f_]], g.SUBS[g.BUS_SUB[to]]; a.plot([s1[1], s2[1]], [s1[0], s2[0]], color="#999999", lw=1.6, zorder=1)
    for s, (la, lo, _) in g.SUBS.items(): a.plot(lo, la, "o", color="k", ms=4, zorder=4); a.text(lo + 0.13, la + 0.2, f"S{s}", fontsize=9)
    S = list(sub); xy = np.array([[g.SUBS[s][1], g.SUBS[s][0]] for s in S]); M = np.array([sub[s] for s in S])
    sc = a.scatter(xy[:, 0], xy[:, 1], s=1, c=[BL] * len(S), alpha=0.65, zorder=3); mx = abs(M).max()
    E = np.hypot(EN, EE); ar = a.annotate("", xy=(-87.2, 32.4), xytext=(-87.2, 32.4), arrowprops=dict(arrowstyle="-|>", lw=2.5, color=GR))
    a.set(xlim=(-88.2, -80.2), ylim=(31.6, 35.2), xticks=[], yticks=[], title="Current into (blue) / out of (orange) the ground"); a.text(-88.0, 31.75, "electric field", color=GR)
    b.plot(tm, BN, color="#dddddd"); b.plot(tm, BE, color="#dddddd"); lb = [b.plot([], [], color=q, label=n)[0] for q, n in ((BL, "north"), (VE, "east"))]
    b.set(xlim=(70, 130), ylim=(-560, 200), ylabel="ΔB (nT)", title="Magnetic disturbance"); b.legend(frameon=False, fontsize=9, loc="lower right", ncol=2)
    c.plot(tm, E, color="#dddddd"); le, = c.plot([], [], color=GR); c.set(xlabel="time (min)", ylabel="|E| (V/km)", title="Induced electric field")
    idx = np.linspace(np.searchsorted(tm, 73), np.searchsorted(tm, 128), 90).astype(int)
    def up(k):
        m = idx[k]; sc.set_sizes(4 + 1500 * abs(M[:, m]) / mx); sc.set_color([BL if v > 0 else VE for v in M[:, m]])
        ar.set_position((-87.2, 32.4)); ar.xy = (-87.2 + 1.3 * EE[m] / E.max() + 1e-6, 32.4 + 1.3 * EN[m] / E.max())
        lb[0].set_data(tm[:m], BN[:m]); lb[1].set_data(tm[:m], BE[:m]); le.set_data(tm[:m], E[:m])
    return render("grid-gic", fig, up, len(idx), still=int(np.argmin(abs(idx - int(np.argmax(E))))), hold=900)


def planning():
    """Concept animation only: sense, bound the obstacle by a sphere, steer by velocity commands."""
    goal = np.array([9.3, 0.4]); obs = [(3.4, 0.35, 0.8), (6.4, -0.55, 0.85)]; rs, fov = 2.6, np.radians(38)
    p, v, H = np.array([0.0, 0.0]), np.array([1.0, 0.0]), []; seen = [set(), set()]
    rng = np.random.default_rng(2); pts = [np.c_[x + r * np.cos(q), y + r * np.sin(q)] for x, y, r in obs for q in [rng.uniform(0, 2 * np.pi, 90)]]
    while np.hypot(*(goal - p)) > 0.12 and len(H) < 400:
        d = goal - p; d /= np.hypot(*d); hd = np.arctan2(*v[::-1])
        for j, P in enumerate(pts):
            w = P - p; dist = np.hypot(*w.T); an = np.abs((np.arctan2(w[:, 1], w[:, 0]) - hd + np.pi) % (2 * np.pi) - np.pi)
            face = ((P - np.array(obs[j][:2])) * -w).sum(1) > 0; seen[j] |= set(np.where((dist < rs) & (an < fov) & face)[0])
            if len(seen[j]) > 3:
                c = np.array(obs[j][:2]); n = p - c; q = np.hypot(*n); gap = q - obs[j][2] - 0.35; n /= q
                if gap < 1.5 and d @ n < 0:
                    tg = np.array([-n[1], n[0]]); tg *= np.sign(tg @ d) or 1; w_ = np.clip(1 - gap / 1.5, 0, 1); d = (1 - w_) * d + w_ * tg; d /= np.hypot(*d)
        v = 0.75 * v + 0.25 * d; v /= np.hypot(*v); p = p + 0.09 * v; H.append((p.copy(), v.copy(), [sorted(s) for s in seen]))
    H = H[::max(1, len(H) // 75)] + [H[-1]]
    fig, a = plt.subplots(figsize=(7.6, 3.2), dpi=100, layout="constrained")
    a.set(xlim=(-0.6, 10), ylim=(-2, 2), aspect="equal", xticks=[], yticks=[]); [s.set_visible(False) for s in a.spines.values()]
    for x, y, r in obs: a.add_patch(Circle((x, y), r, color="#e4e4e4"))
    a.plot(*goal, "*", color=GR, ms=20); a.text(goal[0], goal[1] - 0.6, "goal", ha="center")
    fo = Wedge((0, 0), rs, 0, 1, color=SK, alpha=0.25); a.add_patch(fo); tr, = a.plot([], [], color=BL, lw=2); q, = a.plot([], [], "o", color=BL, ms=11)
    sp = [Circle((x, y), r + 0.35, fill=False, ls="--", lw=1.6, color=VE, visible=False) for x, y, r in obs]; [a.add_patch(c) for c in sp]; dp, = a.plot([], [], ".", color=VE, ms=5)
    def up(k):
        p, v, s = H[k]; h = np.degrees(np.arctan2(v[1], v[0])); fo.set_center(p); fo.set_theta1(h - 38); fo.set_theta2(h + 38)
        tr.set_data([z[0][0] for z in H[:k + 1]], [z[0][1] for z in H[:k + 1]]); q.set_data([p[0]], [p[1]])
        P = np.vstack([pts[j][s[j]] for j in range(2) if s[j]] or [np.empty((0, 2))]); dp.set_data(P[:, 0], P[:, 1])
        for c, z in zip(sp, s): c.set_visible(len(z) > 3)
    return render("motion-planning", fig, up, len(H))


def crane():
    """Concept animation: trolley-pendulum with a plain and a zero-vibration-shaped trapezoidal velocity command."""
    g, L, X, DT, TE = 9.81, 4.0, 8.0, 0.005, 13.0
    half = np.pi * np.sqrt(L / g); am, ramp = 1.6, 1.0; vm = am * ramp; T = X / vm; ts = np.arange(0, TE, DT)
    acc = lambda t: am * ((0 <= t) & (t < ramp)) - am * ((T <= t) & (t < T + ramp))
    runs = []
    for A in (acc(ts), 0.5 * acc(ts) + 0.5 * acc(ts - half)):
        x = v = th = om = 0.0; H = []
        for a in A:
            H.append((x, th)); v += a * DT; x += v * DT
            om += (-g * np.sin(th) - a * np.cos(th)) / L * DT; th += om * DT
        runs.append(np.array(H))
    fig, ax = plt.subplots(2, 2, figsize=(7.8, 4.6), dpi=100, layout="constrained", gridspec_kw={"width_ratios": [1.5, 1]})
    mx = 1.1 * np.degrees(max(abs(H[:, 1]).max() for H in runs)); art = []
    for (a, b), H, name, c in zip(ax, runs, ("Plain move", "Shaped move"), (VE, BL)):
        a.set(xlim=(-1.8, 10.2), ylim=(-5, 0.8), aspect="equal", xticks=[], yticks=[], title=name); [s.set_visible(False) for s in a.spines.values()]
        a.plot([-1.6, 10], [0.22, 0.22], color=GY, lw=3); a.axvline(X, ymax=0.9, color=GR, ls=":", lw=1.5); a.text(X + 0.15, -4.8, "target", color=GR, fontsize=10)
        b.set(xlim=(0, TE), ylim=(-mx, mx), ylabel="swing (deg)"); b.axhline(0, color="k", lw=0.7)
        art.append((a.plot([], [], color="k", lw=1.3)[0], a.plot([], [], "s", color="k", ms=11)[0], a.plot([], [], "s", color=c, ms=16)[0], b.plot([], [], color=c, lw=1.8)[0]))
    ax[1, 1].set_xlabel("time (s)"); N = 96
    def up(k):
        m = int((k + 1) / N * (len(ts) - 1))
        for H, (r, t_, p, s) in zip(runs, art):
            x, th = H[m]; px, pz = x + L * np.sin(th), -L * np.cos(th)
            r.set_data([x, px], [0, pz]); t_.set_data([x], [0]); p.set_data([px], [pz]); s.set_data(ts[:m:5], np.degrees(H[:m:5, 1]))
    return render("crane-sway", fig, up, N, ms=100)


ALL = dict(semistability=semistability, stochastic=stochastic, finitetime=finitetime, discretization=discretization, nontangency=nontangency,
           tether=tether, slack=slack, odmr=odmr, grid=grid, planning=planning, crane=crane)

if __name__ == "__main__":
    names = sys.argv[1:] or [n for n in ALL if n != "grid" or "GIC_CODE" in os.environ]
    os.makedirs(OUT, exist_ok=True)
    with ProcessPoolExecutor(5) as ex:
        for fut in [ex.submit(ALL[n]) for n in names]: print(fut.result(), flush=True)
