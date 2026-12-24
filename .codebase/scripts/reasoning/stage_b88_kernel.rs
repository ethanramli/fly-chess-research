//! Hot loops of stage_b88_fixes.py (CODE=dense or both, SINGLE=1, DOP=lin, RULE=local). Driven by stage_b88_fast.py, which builds this file.
use std::arch::x86_64::*;
use std::{ffi::c_void, slice::from_raw_parts as r, slice::from_raw_parts_mut as w};

/// numpy's bitgen_t, so the draws come from the same generator state as the Python code around it.
#[repr(C)]
pub struct BitGen { st: *mut c_void, u64_: extern "C" fn(*mut c_void) -> u64, u32_: extern "C" fn(*mut c_void) -> u32, dbl: extern "C" fn(*mut c_void) -> f64 }

impl BitGen {
    /// Generator.integers(n), same draws.
    fn below(&self, n: u32) -> usize {
        if n <= 1 { return 0 }
        let draw = || (self.u32_)(self.st) as u64 * n as u64;
        let mut m = draw();
        if (m as u32) < n { let low = n.wrapping_neg() % n; while (m as u32) < low { m = draw() } }
        (m >> 32) as usize
    }
    fn unit(&self) -> f64 { (self.dbl)(self.st) }
}

/// Rational fit, within a few units in the last place of an f32. The library tanh does not run eight at a time.
#[inline(always)]
fn tanh(x: f32) -> f32 {
    let x = x.max(-7.9).min(7.9);
    let q = x * x;
    let p = [2.00018790482477e-13, -8.60467152213735e-11, 5.12229709037114e-08, 1.48572235717979e-05, 6.37261928875436e-04, 4.89352455891786e-03]
        .iter().fold(-2.76076847742355e-16f32, |a, &k| a.mul_add(q, k)) * x;
    p / [1.18534705686654e-04, 2.26843463243900e-03, 4.89352518554385e-03].iter().fold(1.19825839466702e-06f32, |a, &k| a.mul_add(q, k))
}

/// One lesson. a[c][m] is the drive of output cell c for move row m, g[m][c][k] the overlap of rows m and k over the inputs of cell c.
/// # Safety
/// The caller passes arrays of the sizes read below.
#[no_mangle]
pub unsafe extern "C" fn teach(steps: usize, nb: usize, cells: usize, rows: usize, bd: *const i32, u: *const f64, off: *const i32, g: *const f32,
        zz: *const f64, a: *mut f32, v: *const f32, t: f32, eta: f32, out: *const i8, coef: *mut f64, j_: *mut i32, top_: *mut i32, sj: *mut f32, st: *mut f32, pj: *mut f32) {
    let (bd, u, off, v) = (r(bd, steps), r(u, steps), r(off, nb + 1), r(v, cells));
    let (g, zz, out) = (r(g, rows * cells * rows), r(zz, rows), r(out, rows));
    let (a, coef) = (w(a, cells * rows), w(coef, rows * cells));
    let (j_, top_, sj, st, pj) = (w(j_, steps), w(top_, steps), w(sj, steps), w(st, steps), w(pj, steps));
    let (mut s, mut p, mut cdf) = (vec![0f32; rows], vec![0f32; rows], vec![0f64; rows]);
    for i in 0..steps {
        let b = bd[i] as usize;
        let (lo, hi) = (off[b] as usize, off[b + 1] as usize);
        let (s, p, cdf) = (&mut s[..hi - lo], &mut p[..hi - lo], &mut cdf[..hi - lo]);
        s.fill(0.0);
        for (row, &vc) in a.chunks_exact(rows).zip(v) { for (s, &x) in s.iter_mut().zip(&row[lo..hi]) { *s += tanh(x) * vc } }
        let mut top = 0;
        for k in 1..s.len() { if s[k] > s[top] { top = k } }
        let mut sum = 0f32;
        for (p, &x) in p.iter_mut().zip(&*s) { *p = ((x - s[top]) / t).exp(); sum += *p }
        let mut acc = 0f64;
        for (c, p) in cdf.iter_mut().zip(&mut *p) { *p /= sum; acc += *p as f64; *c = acc }
        let j = cdf[..cdf.len() - 1].iter().take_while(|&&c| c / acc <= u[i]).count(); // same rule as Generator.choice
        (j_[i], top_[i], sj[i], st[i], pj[i]) = (j as i32, top as i32, s[j], s[top], p[j]);
        let m = lo + j;
        if out[m] == 0 { continue }
        let e = eta * (out[m] as f32 - s[j].tanh());
        let gm = &g[m * cells * rows..][..cells * rows];
        for (c, (row, gc)) in a.chunks_exact_mut(rows).zip(gm.chunks_exact(rows)).enumerate() {
            let d = e * v[c] * (1.0 - tanh(row[m]).abs());
            coef[m * cells + c] += d as f64;
            let d = (d as f64 / zz[m]) as f32;
            for (x, &q) in row.iter_mut().zip(gc) { *x = q.mul_add(d, *x) }
        }
    }
}

/// The delay pulses do not read the weights, and the output signs v are +1 or -1, so one running sum per Kenyon cell is the whole phase.
/// Single-precision sums in the original order, so the rounding is the original's too. inc: the move rows, overwritten here by their weight steps.
/// # Safety
/// The caller passes arrays of the sizes read below.
#[no_mangle]
pub unsafe extern "C" fn delay(g: *const BitGen, steps: usize, nb: usize, off: *const i32, kc: usize, inc: *mut f32, zz: *const f64, eta: f64, acc: *mut f32) {
    let (g, off, acc) = (&*g, r(off, nb + 1), w(acc, kc));
    let inc = w(inc, off[nb] as usize * kc);
    for (row, &zz) in inc.chunks_exact_mut(kc).zip(r(zz, off[nb] as usize)) { for x in row { *x = (*x as f64 / zz * eta) as f32 } }
    for _ in 0..steps {
        let b = g.below(nb as u32);
        let m = off[b] as usize + g.below((off[b + 1] - off[b]) as u32);
        if g.unit() >= 0.1 { continue }
        let q = &inc[m * kc..][..kc];
        if g.unit() < 0.5 { for (x, &q) in acc.iter_mut().zip(q) { *x += q } } else { for (x, &q) in acc.iter_mut().zip(q) { *x -= q } }
    }
}

/// Scaled activity of n rows, same double-precision steps as (x - mu) / sd, then z - (z @ p) @ p.T for `np` removed directions
/// p. Writes the rounded rows to z and their squared lengths to zz.
/// # Safety
/// The caller passes arrays of the sizes read below.
#[no_mangle]
pub unsafe extern "C" fn scaled(x: *const f32, n: usize, kc: usize, mu: *const f64, sd: *const f64, p: *const f64, np: usize, z: *mut f32, zz: *mut f64) {
    let (mu, sd, p, mut t) = (r(mu, kc), r(sd, kc), r(p, np * kc), vec![0f64; kc]);
    for ((x, z), zz) in r(x, n * kc).chunks_exact(kc).zip(w(z, n * kc).chunks_exact_mut(kc)).zip(w(zz, n)) {
        for (((t, &x), &mu), &sd) in t.iter_mut().zip(x).zip(mu).zip(sd) { *t = (x as f64 - mu) / sd }
        let along: Vec<f64> = p.chunks_exact(kc).map(|p| p.iter().zip(&t).map(|(p, t)| p * t).sum()).collect();
        for (p, a) in p.chunks_exact(kc).zip(along) { for (t, &p) in t.iter_mut().zip(p) { *t -= a * p } }
        let mut sum = [0f64; 8];
        for (z, t) in z.chunks_mut(8).zip(t.chunks(8)) { for ((z, &t), s) in z.iter_mut().zip(t).zip(&mut sum) { *z = t as f32; *s += *z as f64 * *z as f64 } }
        *zz = sum.iter().sum();
    }
}

/// Drive of every output cell for the moves of one board. z[e][m]: inputs x moves, `rows` a multiple of 8. o[c][m] = sum over the inputs e of cell c
/// of weight * z[e][m]. cell[at[e]..at[e + 1]] lists the cells that input e reaches, with the packed weights in the same order.
/// # Safety
/// The caller passes arrays of the sizes read below; the CPU has AVX2 and FMA.
#[no_mangle]
#[target_feature(enable = "avx2,fma")]
pub unsafe extern "C" fn drive(z: *const f32, kc: usize, rows: usize, cells: usize, cell: *const i32, at: *const i32, weight: *const f32, o: *mut f32) {
    let (at, o) = (r(at, kc + 1), w(o, cells * rows));
    let (weight, cell) = (r(weight, at[kc] as usize), r(cell, at[kc] as usize));
    o.fill(0.0);
    for (e, z) in r(z, kc * rows).chunks_exact(rows).enumerate() {
        for i in at[e] as usize..at[e + 1] as usize {
            let (o, k) = (o[cell[i] as usize * rows..][..rows].as_mut_ptr(), _mm256_set1_ps(weight[i]));
            for m in (0..rows).step_by(8) { _mm256_storeu_ps(o.add(m), _mm256_fmadd_ps(_mm256_loadu_ps(z.as_ptr().add(m)), k, _mm256_loadu_ps(o.add(m)))) }
        }
    }
}

/// Copies the weights of the real connections, in the order drive reads them. Returns 1 when that changed any of them.
/// # Safety
/// The caller passes arrays of the sizes read below.
#[no_mangle]
pub unsafe extern "C" fn pack(weight: *const f32, kc: usize, cells: usize, cell: *const i32, at: *const i32, to: *mut f32) -> i32 {
    let at = r(at, kc + 1);
    let (cell, to, mut new) = (r(cell, at[kc] as usize), w(to, at[kc] as usize), 0);
    for (e, row) in r(weight, kc * cells).chunks_exact(cells).enumerate() {
        for i in at[e] as usize..at[e + 1] as usize { let k = row[cell[i] as usize]; new |= to[i].to_bits() ^ k.to_bits(); to[i] = k }
    }
    (new != 0) as i32
}

/// o[m] = (x[m] - mu) @ f for f of kc x 32 weights, three moves at a time so the adder never waits.
/// # Safety
/// The caller passes arrays of the sizes read below; the CPU has AVX2 and FMA.
#[no_mangle]
#[target_feature(enable = "avx2,fma")]
pub unsafe extern "C" fn drive_raw(x: *const f32, n: usize, kc: usize, mu: *const f32, f: *const f32, o: *mut f32) {
    for b in 0..n.div_ceil(3) {
        let here = (n - b * 3).min(3);
        let mut a = [[_mm256_setzero_ps(); 4]; 3];
        let row = [0, 1, 2].map(|i| x.add((b * 3 + i.min(here - 1)) * kc));
        for e in 0..kc {
            let (f, mu) = (f.add(e * 32), _mm256_broadcast_ss(&*mu.add(e)));
            let f = [_mm256_loadu_ps(f), _mm256_loadu_ps(f.add(8)), _mm256_loadu_ps(f.add(16)), _mm256_loadu_ps(f.add(24))];
            for (a, row) in a.iter_mut().zip(row) {
                let x = _mm256_sub_ps(_mm256_broadcast_ss(&*row.add(e)), mu);
                for (a, f) in a.iter_mut().zip(f) { *a = _mm256_fmadd_ps(x, f, *a) }
            }
        }
        for (i, a) in a[..here].iter().enumerate() { for (k, a) in a.iter().enumerate() { _mm256_storeu_ps(o.add((b * 3 + i) * 32 + k * 8), *a) } }
    }
}

/// Overlap table g[m][c][k] = sum over the inputs e of output cell c of z[e][m] * z[e][k], for all pairs of move rows.
/// Set s multiplies inputs idx[ptr[s]..ptr[s + 1]] and then adds the finished sets part[from[s]..from[s + 1]], which all come after it. The first
/// `cells` sets are the output cells. Works on 16 x 16 pieces of the table, so the additions stay in the cache, and fills both halves at once.
/// # Safety
/// The caller passes arrays of the sizes read below; rows is a multiple of 16 and the CPU has AVX2 and FMA.
#[no_mangle]
#[target_feature(enable = "avx2,fma")]
pub unsafe extern "C" fn overlaps(z: *const f32, rows: usize, sets: usize, cells: usize, idx: *const i32, ptr: *const i32, part: *const i32, from: *const i32, g: *mut f32) {
    let (ptr, from) = (r(ptr, sets + 1), r(from, sets + 1));
    let (idx, part, n) = (r(idx, ptr[sets] as usize), r(part, from[sets] as usize), rows / 16);
    let mut pack = vec![0f32; n * idx.len() * 16]; // one strip per 16 rows, inputs in the order the sets use them
    for (p, strip) in pack.chunks_exact_mut(idx.len() * 16).enumerate() {
        for (to, &e) in strip.chunks_exact_mut(16).zip(idx) { to.copy_from_slice(r(z.add(e as usize * rows + p * 16), 16)) }
    }
    let strip = |p: usize| pack.as_ptr().add(p * idx.len() * 16);
    let mut t = vec![[0f32; 256]; sets];
    for p in 0..n { for q in p..n {
        for s in (0..sets).rev() {
            for i in (0..16).step_by(4) {
                let mut a = [[_mm256_setzero_ps(); 2]; 4];
                for e in ptr[s] as usize..ptr[s + 1] as usize {
                    let (x, y) = (strip(p).add(e * 16 + i), strip(q).add(e * 16));
                    let y = [_mm256_loadu_ps(y), _mm256_loadu_ps(y.add(8))];
                    for (k, a) in a.iter_mut().enumerate() { let x = _mm256_broadcast_ss(&*x.add(k)); a[0] = _mm256_fmadd_ps(x, y[0], a[0]); a[1] = _mm256_fmadd_ps(x, y[1], a[1]) }
                }
                for (k, a) in a.iter().enumerate() { let o = t[s].as_mut_ptr().add((i + k) * 16); _mm256_storeu_ps(o, a[0]); _mm256_storeu_ps(o.add(8), a[1]) }
            }
            let (now, done) = t.split_at_mut(s + 1);
            for &d in &part[from[s] as usize..from[s + 1] as usize] { for (x, y) in now[s].iter_mut().zip(&done[d as usize - s - 1]) { *x += y } }
        }
        for (c, t) in t[..cells].iter().enumerate() {
            for i in 0..16 { w(g.add(((p * 16 + i) * cells + c) * rows + q * 16), 16).copy_from_slice(&t[i * 16..][..16]) }
            if p != q { for i in 0..16 { let o = w(g.add(((q * 16 + i) * cells + c) * rows + p * 16), 16); for (k, o) in o.iter_mut().enumerate() { *o = t[k * 16 + i] } } }
        }
    } }
}
