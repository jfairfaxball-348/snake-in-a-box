// Deterministic beam search for a long induced path from a start vertex x0 in Q_n,
// avoiding a forbidden vertex set (vertex avoidance only). Used for c=1 half completion.
#[derive(Clone)]
pub struct St {
    pub path: Vec<u32>,
    pub used: [u64; 8],   // path vertices
    pub dom: [u64; 8],    // vertices adjacent to some path vertex other than the end (unusable)
    pub score: i64,
}
#[inline] fn get(b: &[u64; 8], x: u32) -> bool { b[(x >> 6) as usize] >> (x & 63) & 1 == 1 }
#[inline] fn set(b: &mut [u64; 8], x: u32) { b[(x >> 6) as usize] |= 1u64 << (x & 63); }

pub fn beam(n: usize, forb: &[u32], x0: u32, width: usize, alpha: i64) -> Vec<u32> { beam_cap(n, forb, x0, width, alpha, usize::MAX) }
pub fn beam_cap(n: usize, forb: &[u32], x0: u32, width: usize, alpha: i64, cap: usize) -> Vec<u32> {
    let mut fb = [0u64; 8];
    for &v in forb { set(&mut fb, v); }
    let mut s0 = St { path: vec![x0], used: [0; 8], dom: [0; 8], score: 0 };
    set(&mut s0.used, x0);
    let mut cur = vec![s0];
    let mut best: Vec<u32> = vec![x0];
    let mut mark = vec![0u32; 1 << n];
    let mut stamp = 0u32;
    let mut q: Vec<u32> = Vec::with_capacity(1 << n);
    loop {
        let mut next: Vec<St> = Vec::new();
        for st in cur.iter() {
            let end = *st.path.last().unwrap();
            for b in 0..n {
                let y = end ^ (1 << b);
                if get(&fb, y) || get(&st.used, y) || get(&st.dom, y) { continue; }
                // y must not be adjacent to any path vertex except end
                let mut ok = true;
                for c in 0..n { let z = y ^ (1 << c); if z != end && get(&st.used, z) { ok = false; break; } }
                if !ok { continue; }
                let mut ns = st.clone();
                // end becomes interior: its neighbours become dominated
                for c in 0..n { let z = end ^ (1 << c); if z != y { set(&mut ns.dom, z); } }
                set(&mut ns.used, y);
                ns.path.push(y);
                // score: reachable available vertices from y
                stamp += 1; q.clear(); q.push(y); mark[y as usize] = stamp;
                let mut cnt = [0i64; 2]; let mut qi = 0;
                while qi < q.len() {
                    let x = q[qi]; qi += 1;
                    for c in 0..n {
                        let z = x ^ (1 << c);
                        if mark[z as usize] == stamp || get(&fb, z) || get(&ns.used, z) || get(&ns.dom, z) { continue; }
                        // z adjacent to y is usable only as next; others adjacent to path interior are dominated already
                        mark[z as usize] = stamp; q.push(z); cnt[(z.count_ones() & 1) as usize] += 1;
                    }
                }
                let reach = cnt[0].min(cnt[1]) * 2 + if cnt[0] != cnt[1] { 1 } else { 0 };
                ns.score = (ns.path.len() as i64) * alpha + reach;
                next.push(ns);
            }
        }
        if next.is_empty() { break; }
        next.sort_by(|a, b| b.score.cmp(&a.score));
        // dedupe on (end, used) by simple hash
        let mut seen = std::collections::HashSet::new();
        let mut kept = Vec::with_capacity(width);
        for s in next.into_iter() {
            let key = (s.path.last().cloned().unwrap(), s.used);
            if seen.insert(key) { kept.push(s); if kept.len() >= width { break; } }
        }
        if kept[0].path.len() > best.len() { best = kept[0].path.clone(); }
        if kept[0].path.len() >= cap { return kept[0].path.clone(); }
        cur = kept;
    }
    best
}
